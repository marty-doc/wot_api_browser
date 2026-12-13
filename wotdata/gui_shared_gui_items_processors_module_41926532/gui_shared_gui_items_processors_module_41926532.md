# gui.shared.gui_items.processors.module runtime API

- Module: gui.shared.gui_items.processors.module
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:15Z
- Symbols: 287
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.processors.module

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 71, 
  "attribute_names": [
    "AccountCommands", 
    "BattleAbilityInstaller", 
    "BigWorld", 
    "BookBuyer", 
    "BuyAndInstallItemProcessor", 
    "CURRENCY_TO_SM_TYPE", 
    "CommonModuleInstallProcessor", 
    "Currency", 
    "EVENT_BUS_SCOPE", 
    "EquipSideEffect", 
    "EquipmentInstaller", 
    "EquippedModernizedDeviceDestroyProcessor", 
    "GUI_ITEM_TYPE", 
    "IEpicBattleMetaGameController", 
    "IGuiItemsFactory", 
    "ILobbyContext", 
    "ITEM_PRICE_EMPTY", 
    "ItemDestroyProcessorMessage", 
    "ItemProcessor", 
    "ItemRemovalByDemountKitEvent", 
    "MULTIPLE_SELLING_TEMPLATE", 
    "ModuleBuyer", 
    "ModuleDeconstruct", 
    "ModuleInstallProcessor", 
    "ModuleProcessor", 
    "ModuleSeller", 
    "ModuleTradeProcessor", 
    "ModuleUpgradeProcessor", 
    "MultipleModulesSeller", 
    "OptDeviceInstaller", 
    "OptDeviceRemoveProcessorMessage", 
    "OptDevicesDemountProcessorMessage", 
    "OtherModuleInstaller", 
    "PreviewVehicleModuleInstaller", 
    "PreviewVehicleTurretInstaller", 
    "Processor", 
    "R", 
    "SM_TYPE", 
    "TurretInstaller", 
    "VehicleGun", 
    "VehicleItemProcessor", 
    "VehicleTurret", 
    "_formatCurrencyValue", 
    "_getIconHtmlTagForCurrency", 
    "_logger", 
    "_wrapHtmlMessage", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "formatPrice", 
    "g_eventBus", 
    "getBWFormatter", 
    "getInstallerProcessor", 
    "getItemBuyPrice", 
    "getPreviewInstallerProcessor", 
    "icons", 
    "logging", 
    "makeHtmlString", 
    "makeI18nError", 
    "makeI18nSuccess", 
    "makeSuccess", 
    "plugins", 
    "typing", 
    "vehicles", 
    "viewitems"
  ]
}

### gui.shared.gui_items.processors.module.BattleAbilityInstaller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattleAbilityInstaller__epicMetaGameCtrl", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleInstallProcessor"
  ]
}

### gui.shared.gui_items.processors.module.BattleAbilityInstaller._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.BattleAbilityInstaller"
}

### gui.shared.gui_items.processors.module.BattleAbilityInstaller._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.BattleAbilityInstaller"
}

### gui.shared.gui_items.processors.module.BookBuyer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getMsgCtx"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleBuyer"
  ]
}

### gui.shared.gui_items.processors.module.BookBuyer._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.BookBuyer"
}

### gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_BuyAndInstallItemProcessor__getAdditionalMessages", 
    "_BuyAndInstallItemProcessor__makeConflictMsg", 
    "_formApplyMessage", 
    "_getItemConfirmationData", 
    "_installConfirmatorPluginCls", 
    "_request", 
    "_response", 
    "_storeConfirmatorPluginCls", 
    "_successHandler", 
    "lobbyContext"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleBuyer"
  ]
}

### gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._BuyAndInstallItemProcessor__getAdditionalMessages

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor"
}

### gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._BuyAndInstallItemProcessor__makeConflictMsg

- Kind: method
- Signature: (self, conflictedText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor"
}

### gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._formApplyMessage

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor"
}

### gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._getItemConfirmationData

- Kind: method
- Signature: (self, conflictMsg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor"
}

### gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor"
}

### gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor"
}

### gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor"
}

### gui.shared.gui_items.processors.module.CommonModuleInstallProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getMsgCtx", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleProcessor", 
    "gui.shared.gui_items.processors.VehicleItemProcessor"
  ]
}

### gui.shared.gui_items.processors.module.CommonModuleInstallProcessor._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.CommonModuleInstallProcessor"
}

### gui.shared.gui_items.processors.module.CommonModuleInstallProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.CommonModuleInstallProcessor"
}

### gui.shared.gui_items.processors.module.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.gui_items.processors.module.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.Currency"
}

### gui.shared.gui_items.processors.module.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.Currency"
}

### gui.shared.gui_items.processors.module.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.Currency"
}

### gui.shared.gui_items.processors.module.EVENT_BUS_SCOPE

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

### gui.shared.gui_items.processors.module.EquipSideEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AMMO_AUTO_LOADED", 
    "AMMO_AUTO_LOAD_FAILED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.shared.gui_items.processors.module.EquipmentInstaller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleInstallProcessor"
  ]
}

### gui.shared.gui_items.processors.module.EquipmentInstaller._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.EquipmentInstaller"
}

### gui.shared.gui_items.processors.module.EquipmentInstaller._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.EquipmentInstaller"
}

### gui.shared.gui_items.processors.module.EquippedModernizedDeviceDestroyProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.CommonModuleInstallProcessor"
  ]
}

### gui.shared.gui_items.processors.module.EquippedModernizedDeviceDestroyProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.EquippedModernizedDeviceDestroyProcessor"
}

### gui.shared.gui_items.processors.module.EquippedModernizedDeviceDestroyProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.EquippedModernizedDeviceDestroyProcessor"
}

### gui.shared.gui_items.processors.module.GUI_ITEM_TYPE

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

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController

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

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.module.IGuiItemsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "clear", 
    "createAccountDossier", 
    "createBadge", 
    "createCustomization", 
    "createEquipment", 
    "createGuiItem", 
    "createGuiItemFromCompactDescr", 
    "createGuiItemsOfSameType", 
    "createLootBox", 
    "createModuleMechanicItem", 
    "createOptionalDevice", 
    "createOutfit", 
    "createShell", 
    "createTankman", 
    "createTankmanDossier", 
    "createVehPostProgression", 
    "createVehicle", 
    "createVehicleChassis", 
    "createVehicleDossier", 
    "createVehicleEngine", 
    "createVehicleFuelTank", 
    "createVehicleGun", 
    "createVehicleMechanicItem", 
    "createVehicleRadio", 
    "createVehicleTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.processors.module.IGuiItemsFactory.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createAccountDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createBadge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createGuiItem

- Kind: method
- Signature: (self, itemTypeIdx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createGuiItemFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createGuiItemsOfSameType

- Kind: method
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createLootBox

- Kind: method
- Signature: (self, lootBoxID, lootBoxConfig, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createModuleMechanicItem

- Kind: method
- Signature: (self, mechanic, itemType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createShell

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createTankman

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createTankmanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehPostProgression

- Kind: method
- Signature: (self, vehIntCD, state, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleChassis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleEngine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleFuelTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleMechanicItem

- Kind: method
- Signature: (self, mechanic, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleRadio

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

### gui.shared.gui_items.processors.module.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.processors.module.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

### gui.shared.gui_items.processors.module.ItemDestroyProcessorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getMsgCtx", 
    "_getOperation"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage"
  ]
}

### gui.shared.gui_items.processors.module.ItemDestroyProcessorMessage._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ItemDestroyProcessorMessage"
}

### gui.shared.gui_items.processors.module.ItemDestroyProcessorMessage._getOperation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ItemDestroyProcessorMessage"
}

### gui.shared.gui_items.processors.module.ItemProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_response"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.module.ItemProcessor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ItemProcessor"
}

### gui.shared.gui_items.processors.module.ItemRemovalByDemountKitEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CANCELED", 
    "DECLARED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.gui_items.processors.module.MULTIPLE_SELLING_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.processors.module.ModuleBuyer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getItemCurrencyAndPrice", 
    "_getOpPrice", 
    "_getSysMsgType", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleTradeProcessor"
  ]
}

### gui.shared.gui_items.processors.module.ModuleBuyer._getItemCurrencyAndPrice

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleBuyer"
}

### gui.shared.gui_items.processors.module.ModuleBuyer._getOpPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleBuyer"
}

### gui.shared.gui_items.processors.module.ModuleBuyer._getSysMsgType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleBuyer"
}

### gui.shared.gui_items.processors.module.ModuleBuyer._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleBuyer"
}

### gui.shared.gui_items.processors.module.ModuleBuyer._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleBuyer"
}

### gui.shared.gui_items.processors.module.ModuleDeconstruct

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleSeller"
  ]
}

### gui.shared.gui_items.processors.module.ModuleDeconstruct._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleDeconstruct"
}

### gui.shared.gui_items.processors.module.ModuleInstallProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getMsgCtx", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleProcessor", 
    "gui.shared.gui_items.processors.VehicleItemProcessor"
  ]
}

### gui.shared.gui_items.processors.module.ModuleInstallProcessor._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleInstallProcessor"
}

### gui.shared.gui_items.processors.module.ModuleInstallProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleInstallProcessor"
}

### gui.shared.gui_items.processors.module.ModuleProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT_PREFIX", 
    "ITEMS_MSG_PREFIXES", 
    "_errorHandler", 
    "_formMessage", 
    "_getMsgCtx"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.ItemProcessor"
  ]
}

### gui.shared.gui_items.processors.module.ModuleProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleProcessor"
}

### gui.shared.gui_items.processors.module.ModuleProcessor._formMessage

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleProcessor"
}

### gui.shared.gui_items.processors.module.ModuleProcessor._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleProcessor"
}

### gui.shared.gui_items.processors.module.ModuleSeller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getOpPrice", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleTradeProcessor"
  ]
}

### gui.shared.gui_items.processors.module.ModuleSeller._getOpPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleSeller"
}

### gui.shared.gui_items.processors.module.ModuleSeller._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleSeller"
}

### gui.shared.gui_items.processors.module.ModuleSeller._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleSeller"
}

### gui.shared.gui_items.processors.module.ModuleTradeProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getMsgCtx", 
    "_getOpPrice"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleProcessor"
  ]
}

### gui.shared.gui_items.processors.module.ModuleTradeProcessor._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleTradeProcessor"
}

### gui.shared.gui_items.processors.module.ModuleTradeProcessor._getOpPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleTradeProcessor"
}

### gui.shared.gui_items.processors.module.ModuleUpgradeProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getMsgCtx", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleProcessor"
  ]
}

### gui.shared.gui_items.processors.module.ModuleUpgradeProcessor._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleUpgradeProcessor"
}

### gui.shared.gui_items.processors.module.ModuleUpgradeProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleUpgradeProcessor"
}

### gui.shared.gui_items.processors.module.ModuleUpgradeProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleUpgradeProcessor"
}

### gui.shared.gui_items.processors.module.MultipleModulesSeller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getMsgCtx", 
    "_getPrice", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.module.MultipleModulesSeller._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.MultipleModulesSeller"
}

### gui.shared.gui_items.processors.module.MultipleModulesSeller._getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.MultipleModulesSeller"
}

### gui.shared.gui_items.processors.module.MultipleModulesSeller._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.MultipleModulesSeller"
}

### gui.shared.gui_items.processors.module.MultipleModulesSeller._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.MultipleModulesSeller"
}

### gui.shared.gui_items.processors.module.OptDeviceInstaller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "lobbyContext"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleInstallProcessor"
  ]
}

### gui.shared.gui_items.processors.module.OptDeviceInstaller._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.OptDeviceInstaller"
}

### gui.shared.gui_items.processors.module.OptDeviceInstaller._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.OptDeviceInstaller"
}

### gui.shared.gui_items.processors.module.OptDeviceInstaller._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.OptDeviceInstaller"
}

### gui.shared.gui_items.processors.module.OptDeviceInstaller._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.OptDeviceInstaller"
}

### gui.shared.gui_items.processors.module.OptDeviceRemoveProcessorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_OptDeviceRemoveProcessorMessage__itemsCache", 
    "_OptDeviceRemoveProcessorMessage__wotPlusController", 
    "_getMsgCtx", 
    "_getSuccessMsgType", 
    "makeSuccessMsg"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.messages.items_processor_messages.ItemRemoveProcessorMessage"
  ]
}

### gui.shared.gui_items.processors.module.OptDeviceRemoveProcessorMessage._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.OptDeviceRemoveProcessorMessage"
}

### gui.shared.gui_items.processors.module.OptDeviceRemoveProcessorMessage._getSuccessMsgType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.OptDeviceRemoveProcessorMessage"
}

### gui.shared.gui_items.processors.module.OptDeviceRemoveProcessorMessage.makeSuccessMsg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.OptDeviceRemoveProcessorMessage"
}

### gui.shared.gui_items.processors.module.OptDevicesDemountProcessorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getLayoutPrefix", 
    "_getOperation"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage"
  ]
}

### gui.shared.gui_items.processors.module.OptDevicesDemountProcessorMessage._getLayoutPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.OptDevicesDemountProcessorMessage"
}

### gui.shared.gui_items.processors.module.OptDevicesDemountProcessorMessage._getOperation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.OptDevicesDemountProcessorMessage"
}

### gui.shared.gui_items.processors.module.OtherModuleInstaller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.CommonModuleInstallProcessor"
  ]
}

### gui.shared.gui_items.processors.module.OtherModuleInstaller._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.OtherModuleInstaller"
}

### gui.shared.gui_items.processors.module.PreviewVehicleModuleInstaller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "OTHER_PREVIEW_MODULES", 
    "_request", 
    "itemsFactory"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.OtherModuleInstaller"
  ]
}

### gui.shared.gui_items.processors.module.PreviewVehicleModuleInstaller._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.PreviewVehicleModuleInstaller"
}

### gui.shared.gui_items.processors.module.PreviewVehicleTurretInstaller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_findAvailableGun", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.TurretInstaller"
  ]
}

### gui.shared.gui_items.processors.module.PreviewVehicleTurretInstaller._findAvailableGun

- Kind: method
- Signature: (self, vehicle, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.PreviewVehicleTurretInstaller"
}

### gui.shared.gui_items.processors.module.PreviewVehicleTurretInstaller._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.PreviewVehicleTurretInstaller"
}

### gui.shared.gui_items.processors.module.Processor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "PLUGIN_RES_CODE", 
    "_Processor__confirm", 
    "_Processor__validate", 
    "_errorHandler", 
    "_getResCodeHandler", 
    "_lockedVehicleHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "addPlugin", 
    "addPlugins", 
    "getPluginsByType", 
    "itemsCache", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.processors.module.Processor._Processor__confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.Processor"
}

### gui.shared.gui_items.processors.module.Processor._Processor__validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.Processor"
}

### gui.shared.gui_items.processors.module.Processor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.Processor"
}

### gui.shared.gui_items.processors.module.Processor._getResCodeHandler

- Kind: method
- Signature: (self, code, baseHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.Processor"
}

### gui.shared.gui_items.processors.module.Processor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.Processor"
}

### gui.shared.gui_items.processors.module.Processor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.Processor"
}

### gui.shared.gui_items.processors.module.Processor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.Processor"
}

### gui.shared.gui_items.processors.module.Processor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.Processor"
}

### gui.shared.gui_items.processors.module.Processor.addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.Processor"
}

### gui.shared.gui_items.processors.module.Processor.addPlugins

- Kind: method
- Signature: (self, plugins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.Processor"
}

### gui.shared.gui_items.processors.module.Processor.getPluginsByType

- Kind: method
- Signature: (self, pluginType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.Processor"
}

### gui.shared.gui_items.processors.module.Processor.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.Processor"
}

### gui.shared.gui_items.processors.module.TurretInstaller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_findAvailableGun", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.CommonModuleInstallProcessor"
  ]
}

### gui.shared.gui_items.processors.module.TurretInstaller._findAvailableGun

- Kind: method
- Signature: (self, vehicle, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.TurretInstaller"
}

### gui.shared.gui_items.processors.module.TurretInstaller._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.TurretInstaller"
}

### gui.shared.gui_items.processors.module.TurretInstaller._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.TurretInstaller"
}

### gui.shared.gui_items.processors.module.VehicleGun

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_MECHANICS_FACTORY", 
    "_defaultAmmo", 
    "_getDefaultAmmo", 
    "_getMaxAmmo", 
    "_getShortInfoKey", 
    "_maxAmmo", 
    "defaultAmmo", 
    "getDescriptor", 
    "getGUIEmblemID", 
    "getInstalledVehicles", 
    "getReloadingType", 
    "hasMechanic", 
    "iconName", 
    "isAutoReloadable", 
    "isAutoReloadableWithBoost", 
    "isAutoShoot", 
    "isClipGun", 
    "isDamageMutable", 
    "isDualGun", 
    "isInstalled", 
    "isLowChargeShotGun", 
    "isNonPiercingDamage", 
    "isTwinGun", 
    "maxAmmo", 
    "mayInstall", 
    "userType"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_modules.VehicleModule"
  ]
}

### gui.shared.gui_items.processors.module.VehicleGun._getDefaultAmmo

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

### gui.shared.gui_items.processors.module.VehicleGun._getMaxAmmo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

### gui.shared.gui_items.processors.module.VehicleGun._getShortInfoKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

### gui.shared.gui_items.processors.module.VehicleGun.defaultAmmo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

### gui.shared.gui_items.processors.module.VehicleGun.getDescriptor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

### gui.shared.gui_items.processors.module.VehicleGun.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

### gui.shared.gui_items.processors.module.VehicleGun.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

### gui.shared.gui_items.processors.module.VehicleGun.getReloadingType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

### gui.shared.gui_items.processors.module.VehicleGun.hasMechanic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

### gui.shared.gui_items.processors.module.VehicleGun.iconName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

### gui.shared.gui_items.processors.module.VehicleGun.isAutoReloadable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

### gui.shared.gui_items.processors.module.VehicleGun.isAutoReloadableWithBoost

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

### gui.shared.gui_items.processors.module.VehicleGun.isAutoShoot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

### gui.shared.gui_items.processors.module.VehicleGun.isClipGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

### gui.shared.gui_items.processors.module.VehicleGun.isDamageMutable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

### gui.shared.gui_items.processors.module.VehicleGun.isDualGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

### gui.shared.gui_items.processors.module.VehicleGun.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

### gui.shared.gui_items.processors.module.VehicleGun.isLowChargeShotGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

### gui.shared.gui_items.processors.module.VehicleGun.isNonPiercingDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

### gui.shared.gui_items.processors.module.VehicleGun.isTwinGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

### gui.shared.gui_items.processors.module.VehicleGun.maxAmmo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

### gui.shared.gui_items.processors.module.VehicleGun.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

### gui.shared.gui_items.processors.module.VehicleGun.userType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

### gui.shared.gui_items.processors.module.VehicleItemProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.ItemProcessor"
  ]
}

### gui.shared.gui_items.processors.module.VehicleTurret

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getInstalledVehicles", 
    "iconName", 
    "isGunCarriage", 
    "isInstalled", 
    "mayInstall"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_modules.VehicleModule"
  ]
}

### gui.shared.gui_items.processors.module.VehicleTurret.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleTurret"
}

### gui.shared.gui_items.processors.module.VehicleTurret.iconName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.module.VehicleTurret"
}

### gui.shared.gui_items.processors.module.VehicleTurret.isGunCarriage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.module.VehicleTurret"
}

### gui.shared.gui_items.processors.module.VehicleTurret.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleTurret"
}

### gui.shared.gui_items.processors.module.VehicleTurret.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleTurret"
}

### gui.shared.gui_items.processors.module._formatCurrencyValue

- Kind: function
- Signature: (currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.module._getIconHtmlTagForCurrency

- Kind: function
- Signature: (currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.module._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.shared.gui_items.processors.module._wrapHtmlMessage

- Kind: function
- Signature: (key, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.module.formatPrice

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.module.getBWFormatter

- Kind: function
- Signature: (currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.module.getInstallerProcessor

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.module.getItemBuyPrice

- Kind: function
- Signature: (item, currency, shop)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.module.getPreviewInstallerProcessor

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.module.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.module.makeI18nError

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.module.makeI18nSuccess

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.module.makeSuccess

- Kind: function
- Signature: (userMsg=, msgType=Information, auxData=, msgData=, msgPriority=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.module.viewitems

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

- gui.shared.gui_items.processors.module.BattleAbilityInstaller — DECLARES_METHOD → gui.shared.gui_items.processors.module.BattleAbilityInstaller._request (Runtime class dictionary)
- gui.shared.gui_items.processors.module.BattleAbilityInstaller — DECLARES_METHOD → gui.shared.gui_items.processors.module.BattleAbilityInstaller._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.BattleAbilityInstaller — INHERITS → gui.shared.gui_items.processors.module.ModuleInstallProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.BookBuyer — DECLARES_METHOD → gui.shared.gui_items.processors.module.BookBuyer._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.module.BookBuyer — INHERITS → gui.shared.gui_items.processors.module.ModuleBuyer (Runtime class __bases__)
- gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._BuyAndInstallItemProcessor__getAdditionalMessages (Runtime class dictionary)
- gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._BuyAndInstallItemProcessor__makeConflictMsg (Runtime class dictionary)
- gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._formApplyMessage (Runtime class dictionary)
- gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._getItemConfirmationData (Runtime class dictionary)
- gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor — INHERITS → gui.shared.gui_items.processors.module.ModuleBuyer (Runtime class __bases__)
- gui.shared.gui_items.processors.module.CommonModuleInstallProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.module.CommonModuleInstallProcessor._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.module.CommonModuleInstallProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.module.CommonModuleInstallProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.CommonModuleInstallProcessor — INHERITS → gui.shared.gui_items.processors.VehicleItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.CommonModuleInstallProcessor — INHERITS → gui.shared.gui_items.processors.module.ModuleProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.Currency — DECLARES_METHOD → gui.shared.gui_items.processors.module.Currency.convertExternal (Runtime class dictionary)
- gui.shared.gui_items.processors.module.Currency — DECLARES_METHOD → gui.shared.gui_items.processors.module.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.gui_items.processors.module.Currency — DECLARES_METHOD → gui.shared.gui_items.processors.module.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.gui_items.processors.module.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.processors.module.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.module.EquipSideEffect — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.shared.gui_items.processors.module.EquipmentInstaller — DECLARES_METHOD → gui.shared.gui_items.processors.module.EquipmentInstaller._request (Runtime class dictionary)
- gui.shared.gui_items.processors.module.EquipmentInstaller — DECLARES_METHOD → gui.shared.gui_items.processors.module.EquipmentInstaller._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.EquipmentInstaller — INHERITS → gui.shared.gui_items.processors.module.ModuleInstallProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.EquippedModernizedDeviceDestroyProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.module.EquippedModernizedDeviceDestroyProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.module.EquippedModernizedDeviceDestroyProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.module.EquippedModernizedDeviceDestroyProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.EquippedModernizedDeviceDestroyProcessor — INHERITS → gui.shared.gui_items.processors.module.CommonModuleInstallProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — DECLARES_PROPERTY → gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.shared.gui_items.processors.module.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.processors.module.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.processors.module.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.processors.module.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.processors.module.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.processors.module.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.processors.module.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.processors.module.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.processors.module.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.processors.module.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.processors.module.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.processors.module.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.processors.module.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.processors.module.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.processors.module.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.processors.module.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.update (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.processors.module.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_PROPERTY → gui.shared.gui_items.processors.module.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.gui_items.processors.module.ILobbyContext — DECLARES_PROPERTY → gui.shared.gui_items.processors.module.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.gui_items.processors.module.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.module.ItemDestroyProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.module.ItemDestroyProcessorMessage._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ItemDestroyProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.module.ItemDestroyProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ItemDestroyProcessorMessage — INHERITS → gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.module.ItemProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.module.ItemProcessor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ItemProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.ItemRemovalByDemountKitEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.gui_items.processors.module.ModuleBuyer — DECLARES_METHOD → gui.shared.gui_items.processors.module.ModuleBuyer._getItemCurrencyAndPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleBuyer — DECLARES_METHOD → gui.shared.gui_items.processors.module.ModuleBuyer._getOpPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleBuyer — DECLARES_METHOD → gui.shared.gui_items.processors.module.ModuleBuyer._getSysMsgType (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleBuyer — DECLARES_METHOD → gui.shared.gui_items.processors.module.ModuleBuyer._request (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleBuyer — DECLARES_METHOD → gui.shared.gui_items.processors.module.ModuleBuyer._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleBuyer — INHERITS → gui.shared.gui_items.processors.module.ModuleTradeProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.ModuleDeconstruct — DECLARES_METHOD → gui.shared.gui_items.processors.module.ModuleDeconstruct._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleDeconstruct — INHERITS → gui.shared.gui_items.processors.module.ModuleSeller (Runtime class __bases__)
- gui.shared.gui_items.processors.module.ModuleInstallProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.module.ModuleInstallProcessor._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleInstallProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.module.ModuleInstallProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleInstallProcessor — INHERITS → gui.shared.gui_items.processors.VehicleItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.ModuleInstallProcessor — INHERITS → gui.shared.gui_items.processors.module.ModuleProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.ModuleProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.module.ModuleProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.module.ModuleProcessor._formMessage (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.module.ModuleProcessor._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleProcessor — INHERITS → gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.ModuleSeller — DECLARES_METHOD → gui.shared.gui_items.processors.module.ModuleSeller._getOpPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleSeller — DECLARES_METHOD → gui.shared.gui_items.processors.module.ModuleSeller._request (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleSeller — DECLARES_METHOD → gui.shared.gui_items.processors.module.ModuleSeller._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleSeller — INHERITS → gui.shared.gui_items.processors.module.ModuleTradeProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.ModuleTradeProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.module.ModuleTradeProcessor._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleTradeProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.module.ModuleTradeProcessor._getOpPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleTradeProcessor — INHERITS → gui.shared.gui_items.processors.module.ModuleProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.ModuleUpgradeProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.module.ModuleUpgradeProcessor._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleUpgradeProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.module.ModuleUpgradeProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleUpgradeProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.module.ModuleUpgradeProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleUpgradeProcessor — INHERITS → gui.shared.gui_items.processors.module.ModuleProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.MultipleModulesSeller — DECLARES_METHOD → gui.shared.gui_items.processors.module.MultipleModulesSeller._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.module.MultipleModulesSeller — DECLARES_METHOD → gui.shared.gui_items.processors.module.MultipleModulesSeller._getPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.module.MultipleModulesSeller — DECLARES_METHOD → gui.shared.gui_items.processors.module.MultipleModulesSeller._request (Runtime class dictionary)
- gui.shared.gui_items.processors.module.MultipleModulesSeller — DECLARES_METHOD → gui.shared.gui_items.processors.module.MultipleModulesSeller._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.MultipleModulesSeller — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.OptDeviceInstaller — DECLARES_METHOD → gui.shared.gui_items.processors.module.OptDeviceInstaller._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.OptDeviceInstaller — DECLARES_METHOD → gui.shared.gui_items.processors.module.OptDeviceInstaller._request (Runtime class dictionary)
- gui.shared.gui_items.processors.module.OptDeviceInstaller — DECLARES_METHOD → gui.shared.gui_items.processors.module.OptDeviceInstaller._response (Runtime class dictionary)
- gui.shared.gui_items.processors.module.OptDeviceInstaller — DECLARES_METHOD → gui.shared.gui_items.processors.module.OptDeviceInstaller._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.OptDeviceInstaller — INHERITS → gui.shared.gui_items.processors.module.ModuleInstallProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.OptDeviceRemoveProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.module.OptDeviceRemoveProcessorMessage._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.module.OptDeviceRemoveProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.module.OptDeviceRemoveProcessorMessage._getSuccessMsgType (Runtime class dictionary)
- gui.shared.gui_items.processors.module.OptDeviceRemoveProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.module.OptDeviceRemoveProcessorMessage.makeSuccessMsg (Runtime class dictionary)
- gui.shared.gui_items.processors.module.OptDeviceRemoveProcessorMessage — INHERITS → gui.shared.gui_items.processors.messages.items_processor_messages.ItemRemoveProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.module.OptDevicesDemountProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.module.OptDevicesDemountProcessorMessage._getLayoutPrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.module.OptDevicesDemountProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.module.OptDevicesDemountProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.module.OptDevicesDemountProcessorMessage — INHERITS → gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.module.OtherModuleInstaller — DECLARES_METHOD → gui.shared.gui_items.processors.module.OtherModuleInstaller._request (Runtime class dictionary)
- gui.shared.gui_items.processors.module.OtherModuleInstaller — INHERITS → gui.shared.gui_items.processors.module.CommonModuleInstallProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.PreviewVehicleModuleInstaller — DECLARES_METHOD → gui.shared.gui_items.processors.module.PreviewVehicleModuleInstaller._request (Runtime class dictionary)
- gui.shared.gui_items.processors.module.PreviewVehicleModuleInstaller — INHERITS → gui.shared.gui_items.processors.module.OtherModuleInstaller (Runtime class __bases__)
- gui.shared.gui_items.processors.module.PreviewVehicleTurretInstaller — DECLARES_METHOD → gui.shared.gui_items.processors.module.PreviewVehicleTurretInstaller._findAvailableGun (Runtime class dictionary)
- gui.shared.gui_items.processors.module.PreviewVehicleTurretInstaller — DECLARES_METHOD → gui.shared.gui_items.processors.module.PreviewVehicleTurretInstaller._request (Runtime class dictionary)
- gui.shared.gui_items.processors.module.PreviewVehicleTurretInstaller — INHERITS → gui.shared.gui_items.processors.module.TurretInstaller (Runtime class __bases__)
- gui.shared.gui_items.processors.module.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.module.Processor._Processor__confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.module.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.module.Processor._Processor__validate (Runtime class dictionary)
- gui.shared.gui_items.processors.module.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.module.Processor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.module.Processor._getResCodeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.module.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.module.Processor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.module.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.module.Processor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.module.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.module.Processor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.module.Processor.addPlugin (Runtime class dictionary)
- gui.shared.gui_items.processors.module.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.module.Processor.addPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.module.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.module.Processor.getPluginsByType (Runtime class dictionary)
- gui.shared.gui_items.processors.module.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.module.Processor.request (Runtime class dictionary)
- gui.shared.gui_items.processors.module.Processor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.module.TurretInstaller — DECLARES_METHOD → gui.shared.gui_items.processors.module.TurretInstaller._findAvailableGun (Runtime class dictionary)
- gui.shared.gui_items.processors.module.TurretInstaller — DECLARES_METHOD → gui.shared.gui_items.processors.module.TurretInstaller._request (Runtime class dictionary)
- gui.shared.gui_items.processors.module.TurretInstaller — DECLARES_METHOD → gui.shared.gui_items.processors.module.TurretInstaller._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.TurretInstaller — INHERITS → gui.shared.gui_items.processors.module.CommonModuleInstallProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.processors.module.VehicleGun._getDefaultAmmo (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.processors.module.VehicleGun._getMaxAmmo (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.processors.module.VehicleGun._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.processors.module.VehicleGun.getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.processors.module.VehicleGun.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.processors.module.VehicleGun.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.processors.module.VehicleGun.getReloadingType (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.processors.module.VehicleGun.hasMechanic (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.processors.module.VehicleGun.isAutoReloadable (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.processors.module.VehicleGun.isAutoReloadableWithBoost (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.processors.module.VehicleGun.isAutoShoot (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.processors.module.VehicleGun.isClipGun (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.processors.module.VehicleGun.isDamageMutable (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.processors.module.VehicleGun.isDualGun (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.processors.module.VehicleGun.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.processors.module.VehicleGun.isLowChargeShotGun (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.processors.module.VehicleGun.isNonPiercingDamage (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.processors.module.VehicleGun.isTwinGun (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.processors.module.VehicleGun.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun — DECLARES_PROPERTY → gui.shared.gui_items.processors.module.VehicleGun.defaultAmmo (Runtime property descriptor)
- gui.shared.gui_items.processors.module.VehicleGun — DECLARES_PROPERTY → gui.shared.gui_items.processors.module.VehicleGun.iconName (Runtime property descriptor)
- gui.shared.gui_items.processors.module.VehicleGun — DECLARES_PROPERTY → gui.shared.gui_items.processors.module.VehicleGun.maxAmmo (Runtime property descriptor)
- gui.shared.gui_items.processors.module.VehicleGun — DECLARES_PROPERTY → gui.shared.gui_items.processors.module.VehicleGun.userType (Runtime property descriptor)
- gui.shared.gui_items.processors.module.VehicleGun — INHERITS → gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.shared.gui_items.processors.module.VehicleItemProcessor — INHERITS → gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.VehicleTurret — DECLARES_METHOD → gui.shared.gui_items.processors.module.VehicleTurret.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleTurret — DECLARES_METHOD → gui.shared.gui_items.processors.module.VehicleTurret.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleTurret — DECLARES_METHOD → gui.shared.gui_items.processors.module.VehicleTurret.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleTurret — DECLARES_PROPERTY → gui.shared.gui_items.processors.module.VehicleTurret.iconName (Runtime property descriptor)
- gui.shared.gui_items.processors.module.VehicleTurret — DECLARES_PROPERTY → gui.shared.gui_items.processors.module.VehicleTurret.isGunCarriage (Runtime property descriptor)
- gui.shared.gui_items.processors.module.VehicleTurret — INHERITS → gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.shared.gui_items.processors.module — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.processors.module — IMPORTS → AccountCommands (Runtime module namespace reference)
- gui.shared.gui_items.processors.module — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.gui_items.processors.module — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.processors.module — IMPORTS → gui.shared.formatters.icons (Runtime module namespace reference)
- gui.shared.gui_items.processors.module — IMPORTS → gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- gui.shared.gui_items.processors.module — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.processors.module — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.shared.gui_items.processors.module — IMPORTS → logging (Runtime module namespace reference)
- gui.shared.gui_items.processors.module — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:15Z | runtime_introspection | Read-only REPL inventory: 287 symbols and 284 relationships.
