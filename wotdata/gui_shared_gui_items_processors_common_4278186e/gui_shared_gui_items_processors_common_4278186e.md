# gui.shared.gui_items.processors.common runtime API

- Module: gui.shared.gui_items.processors.common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:14Z
- Symbols: 435
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.processors.common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 73, 
  "attribute_names": [
    "AsyncReturn", 
    "BadgesSelector", 
    "BattleResultsGetter", 
    "BigWorld", 
    "BuyBattleAbilitiesProcessor", 
    "CURRENCY_TO_SM_TYPE", 
    "ClaimRewardForPostProgression", 
    "ConvertBlueprintFragmentProcessor", 
    "Currency", 
    "CustomizationsBuyer", 
    "CustomizationsSeller", 
    "EMPTY_GEOMETRY_ID", 
    "FillingAllUntrainedPerksProcessor", 
    "FreeXPExchanger", 
    "GUI_ITEM_TYPE", 
    "GoldToCreditsExchanger", 
    "GroupedRequestProcessor", 
    "IEpicBattleMetaGameController", 
    "IExchangeRatesWithDiscountsProvider", 
    "IItemsCache", 
    "IVehicleComparisonBasket", 
    "IWotPlusController", 
    "MESSENGER", 
    "MapsBlackListChanger", 
    "MapsBlackListRemover", 
    "MapsBlackListSetter", 
    "Money", 
    "NotificationPriorityLevel", 
    "OutfitApplier", 
    "PREMIUM_TYPE", 
    "PremiumAccountBuyer", 
    "PremiumBonusApplier", 
    "Processor", 
    "R", 
    "REQ_CRITERIA", 
    "RES_ICONS", 
    "SM_TYPE", 
    "SystemMessages", 
    "TankmanBerthsBuyer", 
    "UseCrewBookProcessor", 
    "VehicleChangeNation", 
    "_MapsBlackListSelector", 
    "_logger", 
    "absolute_import", 
    "await_callback", 
    "backport", 
    "copy", 
    "createSystemExchangeNotification", 
    "dependency", 
    "first", 
    "formatGoldPrice", 
    "formatPrice", 
    "getCurrentTime", 
    "getDiscountsRequiredForExchange", 
    "icons", 
    "logging", 
    "makeError", 
    "makeI18nError", 
    "makeI18nSuccess", 
    "makeSuccess", 
    "plugins", 
    "text_styles", 
    "time", 
    "validateOutfitComponent", 
    "viewvalues", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.shared.gui_items.processors.common.AsyncReturn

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

### gui.shared.gui_items.processors.common.BadgesSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_getMessagePrefix", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.common.BadgesSelector._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.BadgesSelector"
}

### gui.shared.gui_items.processors.common.BadgesSelector._getMessagePrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.BadgesSelector"
}

### gui.shared.gui_items.processors.common.BadgesSelector._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.BadgesSelector"
}

### gui.shared.gui_items.processors.common.BattleResultsGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.common.BattleResultsGetter._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.BattleResultsGetter"
}

### gui.shared.gui_items.processors.common.BattleResultsGetter._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.BattleResultsGetter"
}

### gui.shared.gui_items.processors.common.BattleResultsGetter._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.BattleResultsGetter"
}

### gui.shared.gui_items.processors.common.BuyBattleAbilitiesProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BuyBattleAbilitiesProcessor__epicMetaGameCtrl", 
    "_request", 
    "_requestChain"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.common.BuyBattleAbilitiesProcessor._request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.BuyBattleAbilitiesProcessor"
}

### gui.shared.gui_items.processors.common.BuyBattleAbilitiesProcessor._requestChain

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.BuyBattleAbilitiesProcessor"
}

### gui.shared.gui_items.processors.common.ClaimRewardForPostProgression

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.common.ClaimRewardForPostProgression._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.ClaimRewardForPostProgression"
}

### gui.shared.gui_items.processors.common.ClaimRewardForPostProgression._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.ClaimRewardForPostProgression"
}

### gui.shared.gui_items.processors.common.ClaimRewardForPostProgression._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.ClaimRewardForPostProgression"
}

### gui.shared.gui_items.processors.common.ConvertBlueprintFragmentProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.common.ConvertBlueprintFragmentProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.ConvertBlueprintFragmentProcessor"
}

### gui.shared.gui_items.processors.common.Currency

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

### gui.shared.gui_items.processors.common.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Currency"
}

### gui.shared.gui_items.processors.common.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Currency"
}

### gui.shared.gui_items.processors.common.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Currency"
}

### gui.shared.gui_items.processors.common.CustomizationsBuyer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_errorHandler", 
    "_getMsgCtx", 
    "_getTotalPrice", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.common.CustomizationsBuyer._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.CustomizationsBuyer"
}

### gui.shared.gui_items.processors.common.CustomizationsBuyer._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.CustomizationsBuyer"
}

### gui.shared.gui_items.processors.common.CustomizationsBuyer._getTotalPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.CustomizationsBuyer"
}

### gui.shared.gui_items.processors.common.CustomizationsBuyer._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.CustomizationsBuyer"
}

### gui.shared.gui_items.processors.common.CustomizationsBuyer._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.CustomizationsBuyer"
}

### gui.shared.gui_items.processors.common.CustomizationsSeller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_errorHandler", 
    "_getMsgCtx", 
    "_getTotalPrice", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.common.CustomizationsSeller._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.CustomizationsSeller"
}

### gui.shared.gui_items.processors.common.CustomizationsSeller._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.CustomizationsSeller"
}

### gui.shared.gui_items.processors.common.CustomizationsSeller._getTotalPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.CustomizationsSeller"
}

### gui.shared.gui_items.processors.common.CustomizationsSeller._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.CustomizationsSeller"
}

### gui.shared.gui_items.processors.common.CustomizationsSeller._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.CustomizationsSeller"
}

### gui.shared.gui_items.processors.common.EMPTY_GEOMETRY_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.processors.common.FillingAllUntrainedPerksProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.common.FillingAllUntrainedPerksProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.FillingAllUntrainedPerksProcessor"
}

### gui.shared.gui_items.processors.common.FillingAllUntrainedPerksProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.FillingAllUntrainedPerksProcessor"
}

### gui.shared.gui_items.processors.common.FillingAllUntrainedPerksProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.FillingAllUntrainedPerksProcessor"
}

### gui.shared.gui_items.processors.common.FreeXPExchanger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_FreeXPExchanger__exchangeRatesProvider", 
    "_FreeXPExchanger__makeConfirmator", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.common.FreeXPExchanger._FreeXPExchanger__makeConfirmator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.FreeXPExchanger"
}

### gui.shared.gui_items.processors.common.FreeXPExchanger._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.FreeXPExchanger"
}

### gui.shared.gui_items.processors.common.FreeXPExchanger._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.FreeXPExchanger"
}

### gui.shared.gui_items.processors.common.FreeXPExchanger._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.FreeXPExchanger"
}

### gui.shared.gui_items.processors.common.GUI_ITEM_TYPE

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

### gui.shared.gui_items.processors.common.GoldToCreditsExchanger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_GoldToCreditsExchanger__exchangeRatesProvider", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.common.GoldToCreditsExchanger._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.GoldToCreditsExchanger"
}

### gui.shared.gui_items.processors.common.GoldToCreditsExchanger._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.GoldToCreditsExchanger"
}

### gui.shared.gui_items.processors.common.GoldToCreditsExchanger._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.GoldToCreditsExchanger"
}

### gui.shared.gui_items.processors.common.GroupedRequestProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_lockedVehicleHandler", 
    "_makeErrorData", 
    "_makeSuccessData", 
    "_request", 
    "_response"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.common.GroupedRequestProcessor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.GroupedRequestProcessor"
}

### gui.shared.gui_items.processors.common.GroupedRequestProcessor._makeErrorData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.GroupedRequestProcessor"
}

### gui.shared.gui_items.processors.common.GroupedRequestProcessor._makeSuccessData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.GroupedRequestProcessor"
}

### gui.shared.gui_items.processors.common.GroupedRequestProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.GroupedRequestProcessor"
}

### gui.shared.gui_items.processors.common.GroupedRequestProcessor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.GroupedRequestProcessor"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController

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

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "exchange", 
    "freeXpTranslation", 
    "get", 
    "goldToCredits"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider.exchange

- Kind: method
- Signature: (self, currency, toCurrency, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider"
}

### gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider.freeXpTranslation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider"
}

### gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider.get

- Kind: method
- Signature: (self, rateType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider"
}

### gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider.goldToCredits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider"
}

### gui.shared.gui_items.processors.common.IItemsCache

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

### gui.shared.gui_items.processors.common.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.common.IItemsCache"
}

### gui.shared.gui_items.processors.common.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IItemsCache"
}

### gui.shared.gui_items.processors.common.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IItemsCache"
}

### gui.shared.gui_items.processors.common.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.common.IItemsCache"
}

### gui.shared.gui_items.processors.common.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IItemsCache"
}

### gui.shared.gui_items.processors.common.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IItemsCache"
}

### gui.shared.gui_items.processors.common.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.common.IItemsCache"
}

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.addVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.addVehicles

- Kind: method
- Signature: (self, vehCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.applyNewParameters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.cloneVehicle

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.getVehicleAt

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.getVehiclesCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.getVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Kind: method
- Signature: (self, getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.isFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.isReadyToAdd

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.maxVehiclesToCompare

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.removeAllVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.removeVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.revertVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.writeCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

### gui.shared.gui_items.processors.common.IWotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.shared.gui_items.processors.common.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.IWotPlusController"
}

### gui.shared.gui_items.processors.common.MESSENGER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1328, 
  "attribute_names": [
    "BATTLE_HISTORY_DOWNMESSAGE", 
    "BATTLE_HISTORY_HEADER", 
    "BATTLE_HISTORY_LATESTMESSAGE", 
    "BATTLE_HISTORY_TITLE", 
    "BATTLE_HISTORY_UPMESSAGE", 
    "BATTLE_RECEIVERS_CHATISLOCKED", 
    "BATTLE_RECEIVERS_CHATISLOCKEDCOUNTRYCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDOTHERCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDPARENTALCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDTOOLTIP", 
    "BATTLE_RECEIVERS_COMMON", 
    "BATTLE_RECEIVERS_SQUAD", 
    "BATTLE_RECEIVERS_TEAM", 
    "BATTLE_TOOLTIPS_CANCEL", 
    "BATTLE_TOOLTIPS_CHANGERECEIVER", 
    "BATTLE_TOOLTIPS_DEFAULT", 
    "BATTLE_TOOLTIPS_DURINGCHAT", 
    "BATTLE_TOOLTIPS_MUTEPLAYER", 
    "BATTLE_TOOLTIPS_SEND", 
    "BATTLE_TOOLTIPS_STARTCHAT", 
    "BATTLE_TOOLTIPS_TOXICMESSAGE", 
    "BATTLE_TOOLTIPS_USINGCHAT", 
    "BATTLE_TOOLTIPS_WITHSQUAD", 
    "BATTLE_UNKNOWN_ALLY", 
    "BATTLE_UNKNOWN_ENEMY", 
    "CHAT_ACTION_BROADCAST_BATTLE_MESSAGE", 
    "CHAT_ACTION_BROADCAST_UNIT_MESSAGE", 
    "CHAT_ACTION_ENUM", 
    "CHAT_ACTION_FIND_USERS_BY_NAME", 
    "CHAT_ACTION_GET_VOIP_CREDENTIALS", 
    "CHAT_ERROR_CANNOT_BAN_ONESELF", 
    "CHAT_ERROR_ENUM", 
    "CHAT_ERROR_GENERIC_ERROR", 
    "CHAT_ERROR_IS_BUSY", 
    "CHAT_ERROR_NOT_ALLOWED", 
    "CHAT_ERROR_NOT_READY", 
    "CHAT_ERROR_USER_NOT_FOUND", 
    "CHAT_ERROR_WRONG_ARGS", 
    "CHAT_KOREAMESSAGE_CURFEW", 
    "CHAT_KOREAMESSAGE_DAILYLIMIT", 
    "CHAT_KOREAMESSAGE_WEEKLYLIMIT", 
    "CHAT_PARENTCONTROLMESSAGE_TIMELIMIT", 
    "CHAT_PERSONALMESSAGE_WARNINGBODY", 
    "CHAT_PERSONALMESSAGE_WARNINGHEAD", 
    "CHAT_POSTBATTLESHARING_LABEL", 
    "CHAT_TOXICMESSAGES_BLOCKEDMESSAGE", 
    "CLIENT_ACTION_ADD_FRIEND", 
    "CLIENT_ACTION_ADD_GROUP", 
    "CLIENT_ACTION_ADD_IGNORED", 
    "CLIENT_ACTION_APPROVE_FRIENDSHIP", 
    "CLIENT_ACTION_CANCEL_FRIENDSHIP", 
    "CLIENT_ACTION_CHANGE_GROUP", 
    "CLIENT_ACTION_CREATE_USER_ROOM", 
    "CLIENT_ACTION_ENUM", 
    "CLIENT_ACTION_FIND_USERS_BY_PREFIX", 
    "CLIENT_ACTION_JOIN_USER_ROOM", 
    "CLIENT_ACTION_LEAVE_USER_ROOM", 
    "CLIENT_ACTION_REMOVE_FRIEND", 
    "CLIENT_ACTION_REMOVE_IGNORED", 
    "CLIENT_ACTION_REMOVE_NOTE", 
    "CLIENT_ACTION_RQ_FRIENDSHIP", 
    "CLIENT_ACTION_RQ_HISTORY", 
    "CLIENT_ACTION_SEARCH_USER_ROOM", 
    "CLIENT_ACTION_SEND_MESSAGE", 
    "CLIENT_ACTION_SET_MUTE", 
    "CLIENT_ACTION_SET_NOTE", 
    "CLIENT_ACTION_UNSET_MUTE", 
    "CLIENT_BATTLE_ROYALE_SQUAD_DISABLEVOIP", 
    "CLIENT_COMMENDATIONS_COMMS_MUTUAL", 
    "CLIENT_COMMENDATIONS_COMMS_RECEIVED", 
    "CLIENT_COMMENDATIONS_COMMS_SENT", 
    "CLIENT_COMP7_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_ALLIES", 
    "CLIENT_DYNSQUAD_CREATED_ENEMIES", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_USER", 
    "CLIENT_DYNSQUAD_INVITERECEIVED", 
    "CLIENT_DYNSQUAD_INVITERECEIVED_ANONYMIZED", 
    "CLIENT_DYNSQUAD_INVITESENT", 
    "CLIENT_ERRORS_COMMANDINCOOLDOWN_SUSPENDEDTEXT", 
    "CLIENT_ERROR_ACTION_IN_COOLDOWN", 
    "CLIENT_ERROR_ACTION_IN_COOLDOWN_WO_PERIOD", 
    "CLIENT_ERROR_BROADCASTINCOOLDOWN", 
    "CLIENT_ERROR_CHANNEL_ENUM", 
    "CLIENT_ERROR_CHANNEL_LIMIT_REACHED", 
    "CLIENT_ERROR_CHANNEL_NAME_ALREADY_EXISTS", 
    "CLIENT_ERROR_CHANNEL_NAME_EMPTY", 
    "CLIENT_ERROR_CHANNEL_NAME_INVALID", 
    "CLIENT_ERROR_CHANNEL_PASSWORDS_NOT_EQUALS", 
    "CLIENT_ERROR_CHANNEL_PASSWORD_EMPTY", 
    "CLIENT_ERROR_CHANNEL_PASSWORD_INVALID", 
    "CLIENT_ERROR_CHANNEL_RETYPE_EMPTY", 
    "CLIENT_ERROR_CHANNEL_RETYPE_INVALID", 
    "CLIENT_ERROR_COMMANDINCOOLDOWN_LIMITED", 
    "CLIENT_ERROR_COMMANDINCOOLDOWN_UNLIMITED", 
    "CLIENT_ERROR_COMMAND_GENERIC_ERROR", 
    "CLIENT_ERROR_COMMAND_IN_COOLDOWN_WO_NAME", 
    "CLIENT_ERROR_COMMAND_NOT_SUPPORTED", 
    "CLIENT_ERROR_COMMAND_WRONG_BAN_PERIOD", 
    "CLIENT_ERROR_COMMAND_WRONG_BAN_TYPE", 
    "CLIENT_ERROR_COMMAND_WRONG_PLAYER_NAME", 
    "CLIENT_ERROR_CONTACT_BLOCK_ITEM_EXISTS", 
    "CLIENT_ERROR_CONTACT_BLOCK_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_CONTACT_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_ENUM", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_APPROVED", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_CANCELED", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_RQ_PROCESS", 
    "CLIENT_ERROR_CONTACT_GROUP_EMPTY", 
    "CLIENT_ERROR_CONTACT_GROUP_EXISTS", 
    "CLIENT_ERROR_CONTACT_GROUP_INVALID_NAME", 
    "CLIENT_ERROR_CONTACT_GROUP_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_MUTED_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_NOTE_EMPTY", 
    "CLIENT_ERROR_CONTACT_NOTE_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_ROSTER_ITEM_EXISTS", 
    "CLIENT_ERROR_CONTACT_ROSTER_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_LIMIT_CHANNEL_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_ENUM", 
    "CLIENT_ERROR_LIMIT_GROUP_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_MAX_BLOCK_ITEMS", 
    "CLIENT_ERROR_LIMIT_MAX_GROUP", 
    "CLIENT_ERROR_LIMIT_MAX_ROSTER_ITEMS", 
    "CLIENT_ERROR_LIMIT_NOTE_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_PWD_INVALID_LENGTH", 
    "CLIENT_ERROR_SHARED_DBID_INVALID", 
    "CLIENT_ERROR_SHARED_ENUM", 
    "CLIENT_ERROR_SHARED_GENERIC", 
    "CLIENT_ERROR_SHARED_LOCKED", 
    "CLIENT_ERROR_SHARED_NAME_EMPTY", 
    "CLIENT_ERROR_SHARED_NAME_INVALID", 
    "CLIENT_ERROR_SHARED_NOT_CONNECTED", 
    "CLIENT_ERROR_SHARED_NOT_SUPPORTED", 
    "CLIENT_ERROR_SHARED_TRY_LATER", 
    "CLIENT_ERROR_SHARED_WAITING_BEFORE_START", 
    "CLIENT_ERROR_SHARED_WRONG_ARGS", 
    "CLIENT_INFORMATION_ADDTOFRIENDS_MESSAGE", 
    "CLIENT_INFORMATION_ADDTOIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_ADDTOTMPIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_EMPTYSEARCHRESULT_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMFRIENDS_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMTMPIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_SETMUTED_MESSAGE", 
    "CLIENT_INFORMATION_UNSETMUTED_MESSAGE", 
    "CLIENT_WARNING_AFKWARNING_MESSAGE", 
    "CLIENT_WARNING_EMPTYUSERSEARCHTOKEN_MESSAGE", 
    "CLIENT_WARNING_EMPTYUSERSEARCHTOKEN_TITLE", 
    "CLIENT_WARNING_INVALIDUSERSEARCHTOKEN_MESSAGE", 
    "CLIENT_WARNING_INVALIDUSERSEARCHTOKEN_TITLE", 
    "COMMAND_ACCEPTINVITE", 
    "COMMAND_ADDFRIEND", 
    "COMMAND_ADDIGNORED", 
    "COMMAND_BROADCAST", 
    "COMMAND_CREATECHATCHANNEL", 
    "COMMAND_CREATEINVITE", 
    "COMMAND_CREATEPRIVATE", 
    "COMMAND_FINDCHATCHANNELS", 
    "COMMAND_FINDUSER", 
    "COMMAND_GETACTIVEINVITES", 
    "COMMAND_GETARCHIVEINVITES", 
    "COMMAND_GETMEMBERSCOUNT", 
    "COMMAND_LEAVECHATCHANNEL", 
    "COMMAND_REJECTINVITE", 
    "COMMAND_REMOVEFRIEND", 
    "COMMAND_REMOVEIGNORED", 
    "COMMAND_REQUESTCHATCHANNELMEMBERS", 
    "COMMAND_REQUESTSYSTEMCHATCHANNELS", 
    "COMMAND_SETMUTED", 
    "COMMAND_SUCCESS_ENUM", 
    "COMMAND_SUCCESS_USERBAN", 
    "COMMAND_SUCCESS_USERUNBAN", 
    "COMMAND_UNSETMUTED", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY_HEADER", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
  

### gui.shared.gui_items.processors.common.MESSENGER.chat_action

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.MESSENGER"
}

### gui.shared.gui_items.processors.common.MESSENGER.chat_error

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.MESSENGER"
}

### gui.shared.gui_items.processors.common.MESSENGER.client_action

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.MESSENGER"
}

### gui.shared.gui_items.processors.common.MESSENGER.client_error_channel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.MESSENGER"
}

### gui.shared.gui_items.processors.common.MESSENGER.client_error_contact

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.MESSENGER"
}

### gui.shared.gui_items.processors.common.MESSENGER.client_error_limit

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.MESSENGER"
}

### gui.shared.gui_items.processors.common.MESSENGER.client_error_shared

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.MESSENGER"
}

### gui.shared.gui_items.processors.common.MESSENGER.command_success

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.MESSENGER"
}

### gui.shared.gui_items.processors.common.MESSENGER.currencyUpdateSelect

- Kind: method
- Signature: (cls, operationName, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.MESSENGER"
}

### gui.shared.gui_items.processors.common.MESSENGER.listview_emptylist

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.MESSENGER"
}

### gui.shared.gui_items.processors.common.MESSENGER.personalMissionText

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.MESSENGER"
}

### gui.shared.gui_items.processors.common.MESSENGER.server_error_user_room_creation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.MESSENGER"
}

### gui.shared.gui_items.processors.common.MapsBlackListChanger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.common._MapsBlackListSelector"
  ]
}

### gui.shared.gui_items.processors.common.MapsBlackListRemover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.common._MapsBlackListSelector"
  ]
}

### gui.shared.gui_items.processors.common.MapsBlackListSetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.common._MapsBlackListSelector"
  ]
}

### gui.shared.gui_items.processors.common.Money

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

### gui.shared.gui_items.processors.common.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

### gui.shared.gui_items.processors.common.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.processors.common.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.NotificationPriorityLevel"
}

### gui.shared.gui_items.processors.common.OutfitApplier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_errorHandler", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.common.OutfitApplier._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.OutfitApplier"
}

### gui.shared.gui_items.processors.common.OutfitApplier._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.OutfitApplier"
}

### gui.shared.gui_items.processors.common.PREMIUM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AFFECTING_TYPES", 
    "AFFECTING_TYPES_SET", 
    "ANY", 
    "BASIC", 
    "NONE", 
    "PLUS", 
    "TYPES_SORTED", 
    "VIP", 
    "activePremium", 
    "initialData"
  ], 
  "bases": []
}

### gui.shared.gui_items.processors.common.PREMIUM_TYPE.activePremium

- Kind: method
- Signature: (cls, premMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.PREMIUM_TYPE"
}

### gui.shared.gui_items.processors.common.PREMIUM_TYPE.initialData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.PREMIUM_TYPE"
}

### gui.shared.gui_items.processors.common.PremiumAccountBuyer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_PremiumAccountBuyer__getConfirmator", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.common.PremiumAccountBuyer._PremiumAccountBuyer__getConfirmator

- Kind: method
- Signature: (self, withoutBenefits, period, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.PremiumAccountBuyer"
}

### gui.shared.gui_items.processors.common.PremiumAccountBuyer._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.PremiumAccountBuyer"
}

### gui.shared.gui_items.processors.common.PremiumAccountBuyer._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.PremiumAccountBuyer"
}

### gui.shared.gui_items.processors.common.PremiumAccountBuyer._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.PremiumAccountBuyer"
}

### gui.shared.gui_items.processors.common.PremiumBonusApplier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_getMessagePrefix", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.common.PremiumBonusApplier._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.PremiumBonusApplier"
}

### gui.shared.gui_items.processors.common.PremiumBonusApplier._getMessagePrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.PremiumBonusApplier"
}

### gui.shared.gui_items.processors.common.PremiumBonusApplier._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.PremiumBonusApplier"
}

### gui.shared.gui_items.processors.common.Processor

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

### gui.shared.gui_items.processors.common.Processor._Processor__confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Processor"
}

### gui.shared.gui_items.processors.common.Processor._Processor__validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Processor"
}

### gui.shared.gui_items.processors.common.Processor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Processor"
}

### gui.shared.gui_items.processors.common.Processor._getResCodeHandler

- Kind: method
- Signature: (self, code, baseHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Processor"
}

### gui.shared.gui_items.processors.common.Processor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Processor"
}

### gui.shared.gui_items.processors.common.Processor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Processor"
}

### gui.shared.gui_items.processors.common.Processor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Processor"
}

### gui.shared.gui_items.processors.common.Processor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Processor"
}

### gui.shared.gui_items.processors.common.Processor.addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Processor"
}

### gui.shared.gui_items.processors.common.Processor.addPlugins

- Kind: method
- Signature: (self, plugins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Processor"
}

### gui.shared.gui_items.processors.common.Processor.getPluginsByType

- Kind: method
- Signature: (self, pluginType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Processor"
}

### gui.shared.gui_items.processors.common.Processor.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.Processor"
}

### gui.shared.gui_items.processors.common.REQ_CRITERIA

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

### gui.shared.gui_items.processors.common.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.REQ_CRITERIA"
}

### gui.shared.gui_items.processors.common.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.REQ_CRITERIA"
}

### gui.shared.gui_items.processors.common.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.REQ_CRITERIA"
}

### gui.shared.gui_items.processors.common.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.REQ_CRITERIA"
}

### gui.shared.gui_items.processors.common.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.REQ_CRITERIA"
}

### gui.shared.gui_items.processors.common.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.REQ_CRITERIA"
}

### gui.shared.gui_items.processors.common.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.REQ_CRITERIA"
}

### gui.shared.gui_items.processors.common.RES_ICONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACH

### gui.shared.gui_items.processors.common.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

### gui.shared.gui_items.processors.common.TankmanBerthsBuyer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.common.TankmanBerthsBuyer._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.TankmanBerthsBuyer"
}

### gui.shared.gui_items.processors.common.TankmanBerthsBuyer._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.TankmanBerthsBuyer"
}

### gui.shared.gui_items.processors.common.TankmanBerthsBuyer._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.TankmanBerthsBuyer"
}

### gui.shared.gui_items.processors.common.UseCrewBookProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_makeSuccessData", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.GroupedRequestProcessor"
  ]
}

### gui.shared.gui_items.processors.common.UseCrewBookProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.UseCrewBookProcessor"
}

### gui.shared.gui_items.processors.common.UseCrewBookProcessor._makeSuccessData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.UseCrewBookProcessor"
}

### gui.shared.gui_items.processors.common.UseCrewBookProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.UseCrewBookProcessor"
}

### gui.shared.gui_items.processors.common.VehicleChangeNation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_comparisonBasket", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.common.VehicleChangeNation._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.VehicleChangeNation"
}

### gui.shared.gui_items.processors.common.VehicleChangeNation._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.VehicleChangeNation"
}

### gui.shared.gui_items.processors.common.VehicleChangeNation._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common.VehicleChangeNation"
}

### gui.shared.gui_items.processors.common._MapsBlackListSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_SKIPPED_MAP_ID_LOWER_BOUND", 
    "_errorHandler", 
    "_getMessagePrefix", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.common._MapsBlackListSelector._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common._MapsBlackListSelector"
}

### gui.shared.gui_items.processors.common._MapsBlackListSelector._getMessagePrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common._MapsBlackListSelector"
}

### gui.shared.gui_items.processors.common._MapsBlackListSelector._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common._MapsBlackListSelector"
}

### gui.shared.gui_items.processors.common._MapsBlackListSelector._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.common._MapsBlackListSelector"
}

### gui.shared.gui_items.processors.common._logger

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

### gui.shared.gui_items.processors.common.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.common.createSystemExchangeNotification

- Kind: function
- Signature: (discounts, goldAmount, defaultRate, baseRate, isPersonalUnlimRate, exchangeType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.common.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.common.formatGoldPrice

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.common.formatPrice

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.common.getCurrentTime

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.common.getDiscountsRequiredForExchange

- Kind: function
- Signature: (discounts, goldExchangeAmount, currentTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.common.makeError

- Kind: function
- Signature: (userMsg=, msgType=Error, auxData=, msgData=, msgPriority=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.common.makeI18nError

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.common.makeI18nSuccess

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.common.makeSuccess

- Kind: function
- Signature: (userMsg=, msgType=Information, auxData=, msgData=, msgPriority=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.common.validateOutfitComponent

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.common.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.common.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.common.wg_await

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

- gui.shared.gui_items.processors.common.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.shared.gui_items.processors.common.BadgesSelector — DECLARES_METHOD → gui.shared.gui_items.processors.common.BadgesSelector._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.BadgesSelector — DECLARES_METHOD → gui.shared.gui_items.processors.common.BadgesSelector._getMessagePrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.common.BadgesSelector — DECLARES_METHOD → gui.shared.gui_items.processors.common.BadgesSelector._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.BadgesSelector — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.BattleResultsGetter — DECLARES_METHOD → gui.shared.gui_items.processors.common.BattleResultsGetter._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.BattleResultsGetter — DECLARES_METHOD → gui.shared.gui_items.processors.common.BattleResultsGetter._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.BattleResultsGetter — DECLARES_METHOD → gui.shared.gui_items.processors.common.BattleResultsGetter._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.BattleResultsGetter — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.BuyBattleAbilitiesProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.common.BuyBattleAbilitiesProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.BuyBattleAbilitiesProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.common.BuyBattleAbilitiesProcessor._requestChain (Runtime class dictionary)
- gui.shared.gui_items.processors.common.BuyBattleAbilitiesProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.ClaimRewardForPostProgression — DECLARES_METHOD → gui.shared.gui_items.processors.common.ClaimRewardForPostProgression._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.ClaimRewardForPostProgression — DECLARES_METHOD → gui.shared.gui_items.processors.common.ClaimRewardForPostProgression._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.ClaimRewardForPostProgression — DECLARES_METHOD → gui.shared.gui_items.processors.common.ClaimRewardForPostProgression._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.ClaimRewardForPostProgression — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.ConvertBlueprintFragmentProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.common.ConvertBlueprintFragmentProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.ConvertBlueprintFragmentProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.Currency — DECLARES_METHOD → gui.shared.gui_items.processors.common.Currency.convertExternal (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Currency — DECLARES_METHOD → gui.shared.gui_items.processors.common.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Currency — DECLARES_METHOD → gui.shared.gui_items.processors.common.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.processors.common.CustomizationsBuyer — DECLARES_METHOD → gui.shared.gui_items.processors.common.CustomizationsBuyer._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.CustomizationsBuyer — DECLARES_METHOD → gui.shared.gui_items.processors.common.CustomizationsBuyer._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.common.CustomizationsBuyer — DECLARES_METHOD → gui.shared.gui_items.processors.common.CustomizationsBuyer._getTotalPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.common.CustomizationsBuyer — DECLARES_METHOD → gui.shared.gui_items.processors.common.CustomizationsBuyer._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.CustomizationsBuyer — DECLARES_METHOD → gui.shared.gui_items.processors.common.CustomizationsBuyer._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.CustomizationsBuyer — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.CustomizationsSeller — DECLARES_METHOD → gui.shared.gui_items.processors.common.CustomizationsSeller._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.CustomizationsSeller — DECLARES_METHOD → gui.shared.gui_items.processors.common.CustomizationsSeller._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.common.CustomizationsSeller — DECLARES_METHOD → gui.shared.gui_items.processors.common.CustomizationsSeller._getTotalPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.common.CustomizationsSeller — DECLARES_METHOD → gui.shared.gui_items.processors.common.CustomizationsSeller._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.CustomizationsSeller — DECLARES_METHOD → gui.shared.gui_items.processors.common.CustomizationsSeller._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.CustomizationsSeller — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.FillingAllUntrainedPerksProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.common.FillingAllUntrainedPerksProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.FillingAllUntrainedPerksProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.common.FillingAllUntrainedPerksProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.FillingAllUntrainedPerksProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.common.FillingAllUntrainedPerksProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.FillingAllUntrainedPerksProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.FreeXPExchanger — DECLARES_METHOD → gui.shared.gui_items.processors.common.FreeXPExchanger._FreeXPExchanger__makeConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.common.FreeXPExchanger — DECLARES_METHOD → gui.shared.gui_items.processors.common.FreeXPExchanger._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.FreeXPExchanger — DECLARES_METHOD → gui.shared.gui_items.processors.common.FreeXPExchanger._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.FreeXPExchanger — DECLARES_METHOD → gui.shared.gui_items.processors.common.FreeXPExchanger._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.FreeXPExchanger — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.processors.common.GoldToCreditsExchanger — DECLARES_METHOD → gui.shared.gui_items.processors.common.GoldToCreditsExchanger._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.GoldToCreditsExchanger — DECLARES_METHOD → gui.shared.gui_items.processors.common.GoldToCreditsExchanger._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.GoldToCreditsExchanger — DECLARES_METHOD → gui.shared.gui_items.processors.common.GoldToCreditsExchanger._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.GoldToCreditsExchanger — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.GroupedRequestProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.common.GroupedRequestProcessor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.GroupedRequestProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.common.GroupedRequestProcessor._makeErrorData (Runtime class dictionary)
- gui.shared.gui_items.processors.common.GroupedRequestProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.common.GroupedRequestProcessor._makeSuccessData (Runtime class dictionary)
- gui.shared.gui_items.processors.common.GroupedRequestProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.common.GroupedRequestProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.GroupedRequestProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.common.GroupedRequestProcessor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.common.GroupedRequestProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — DECLARES_PROPERTY → gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider — DECLARES_METHOD → gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider — DECLARES_METHOD → gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)
- gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.processors.common.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.processors.common.IItemsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.processors.common.IItemsCache.init (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.processors.common.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.processors.common.IItemsCache.update (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.processors.common.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.gui_items.processors.common.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.processors.common.IItemsCache.items (Runtime property descriptor)
- gui.shared.gui_items.processors.common.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.processors.common.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.processors.common.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket — DECLARES_METHOD → gui.shared.gui_items.processors.common.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket — DECLARES_METHOD → gui.shared.gui_items.processors.common.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket — DECLARES_METHOD → gui.shared.gui_items.processors.common.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket — DECLARES_METHOD → gui.shared.gui_items.processors.common.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket — DECLARES_METHOD → gui.shared.gui_items.processors.common.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket — DECLARES_METHOD → gui.shared.gui_items.processors.common.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket — DECLARES_METHOD → gui.shared.gui_items.processors.common.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket — DECLARES_METHOD → gui.shared.gui_items.processors.common.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket — DECLARES_METHOD → gui.shared.gui_items.processors.common.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket — DECLARES_METHOD → gui.shared.gui_items.processors.common.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket — DECLARES_METHOD → gui.shared.gui_items.processors.common.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket — DECLARES_METHOD → gui.shared.gui_items.processors.common.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket — DECLARES_METHOD → gui.shared.gui_items.processors.common.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket — DECLARES_METHOD → gui.shared.gui_items.processors.common.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket — DECLARES_METHOD → gui.shared.gui_items.processors.common.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket — DECLARES_METHOD → gui.shared.gui_items.processors.common.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket — DECLARES_PROPERTY → gui.shared.gui_items.processors.common.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket — DECLARES_PROPERTY → gui.shared.gui_items.processors.common.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.getState (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.getTier (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.common.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.processors.common.MESSENGER — DECLARES_METHOD → gui.shared.gui_items.processors.common.MESSENGER.chat_action (Runtime class dictionary)
- gui.shared.gui_items.processors.common.MESSENGER — DECLARES_METHOD → gui.shared.gui_items.processors.common.MESSENGER.chat_error (Runtime class dictionary)
- gui.shared.gui_items.processors.common.MESSENGER — DECLARES_METHOD → gui.shared.gui_items.processors.common.MESSENGER.client_action (Runtime class dictionary)
- gui.shared.gui_items.processors.common.MESSENGER — DECLARES_METHOD → gui.shared.gui_items.processors.common.MESSENGER.client_error_channel (Runtime class dictionary)
- gui.shared.gui_items.processors.common.MESSENGER — DECLARES_METHOD → gui.shared.gui_items.processors.common.MESSENGER.client_error_contact (Runtime class dictionary)
- gui.shared.gui_items.processors.common.MESSENGER — DECLARES_METHOD → gui.shared.gui_items.processors.common.MESSENGER.client_error_limit (Runtime class dictionary)
- gui.shared.gui_items.processors.common.MESSENGER — DECLARES_METHOD → gui.shared.gui_items.processors.common.MESSENGER.client_error_shared (Runtime class dictionary)
- gui.shared.gui_items.processors.common.MESSENGER — DECLARES_METHOD → gui.shared.gui_items.processors.common.MESSENGER.command_success (Runtime class dictionary)
- gui.shared.gui_items.processors.common.MESSENGER — DECLARES_METHOD → gui.shared.gui_items.processors.common.MESSENGER.currencyUpdateSelect (Runtime class dictionary)
- gui.shared.gui_items.processors.common.MESSENGER — DECLARES_METHOD → gui.shared.gui_items.processors.common.MESSENGER.listview_emptylist (Runtime class dictionary)
- gui.shared.gui_items.processors.common.MESSENGER — DECLARES_METHOD → gui.shared.gui_items.processors.common.MESSENGER.personalMissionText (Runtime class dictionary)
- gui.shared.gui_items.processors.common.MESSENGER — DECLARES_METHOD → gui.shared.gui_items.processors.common.MESSENGER.server_error_user_room_creation (Runtime class dictionary)
- gui.shared.gui_items.processors.common.MESSENGER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.common.MapsBlackListChanger — INHERITS → gui.shared.gui_items.processors.common._MapsBlackListSelector (Runtime class __bases__)
- gui.shared.gui_items.processors.common.MapsBlackListRemover — INHERITS → gui.shared.gui_items.processors.common._MapsBlackListSelector (Runtime class __bases__)
- gui.shared.gui_items.processors.common.MapsBlackListSetter — INHERITS → gui.shared.gui_items.processors.common._MapsBlackListSelector (Runtime class __bases__)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money._Money__convert (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money._copy (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money._setValue (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.apply (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.copy (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.exchange (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.get (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.getNegative (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.getPositive (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.getShortage (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.getSignValue (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.hasMoney (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.isCompound (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.isDefined (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.isSet (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.items (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.iterallitems (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.iteritems (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.makeFrom (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.makeMoney (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.replace (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.replaceAll (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.toAbs (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.toDict (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.toDictsList (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.toNonNegative (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_METHOD → gui.shared.gui_items.processors.common.Money.toSignDict (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money — DECLARES_PROPERTY → gui.shared.gui_items.processors.common.Money.bpcoin (Runtime property descriptor)
- gui.shared.gui_items.processors.common.Money — DECLARES_PROPERTY → gui.shared.gui_items.processors.common.Money.credits (Runtime property descriptor)
- gui.shared.gui_items.processors.common.Money — DECLARES_PROPERTY → gui.shared.gui_items.processors.common.Money.crystal (Runtime property descriptor)
- gui.shared.gui_items.processors.common.Money — DECLARES_PROPERTY → gui.shared.gui_items.processors.common.Money.currencies (Runtime property descriptor)
- gui.shared.gui_items.processors.common.Money — DECLARES_PROPERTY → gui.shared.gui_items.processors.common.Money.equipCoin (Runtime property descriptor)
- gui.shared.gui_items.processors.common.Money — DECLARES_PROPERTY → gui.shared.gui_items.processors.common.Money.eventCoin (Runtime property descriptor)
- gui.shared.gui_items.processors.common.Money — DECLARES_PROPERTY → gui.shared.gui_items.processors.common.Money.gold (Runtime property descriptor)
- gui.shared.gui_items.processors.common.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.common.NotificationPriorityLevel — DECLARES_METHOD → gui.shared.gui_items.processors.common.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.shared.gui_items.processors.common.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.common.OutfitApplier — DECLARES_METHOD → gui.shared.gui_items.processors.common.OutfitApplier._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.OutfitApplier — DECLARES_METHOD → gui.shared.gui_items.processors.common.OutfitApplier._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.OutfitApplier — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.PREMIUM_TYPE — DECLARES_METHOD → gui.shared.gui_items.processors.common.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.shared.gui_items.processors.common.PREMIUM_TYPE — DECLARES_METHOD → gui.shared.gui_items.processors.common.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.shared.gui_items.processors.common.PremiumAccountBuyer — DECLARES_METHOD → gui.shared.gui_items.processors.common.PremiumAccountBuyer._PremiumAccountBuyer__getConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.common.PremiumAccountBuyer — DECLARES_METHOD → gui.shared.gui_items.processors.common.PremiumAccountBuyer._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.PremiumAccountBuyer — DECLARES_METHOD → gui.shared.gui_items.processors.common.PremiumAccountBuyer._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.PremiumAccountBuyer — DECLARES_METHOD → gui.shared.gui_items.processors.common.PremiumAccountBuyer._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.PremiumAccountBuyer — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.PremiumBonusApplier — DECLARES_METHOD → gui.shared.gui_items.processors.common.PremiumBonusApplier._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.PremiumBonusApplier — DECLARES_METHOD → gui.shared.gui_items.processors.common.PremiumBonusApplier._getMessagePrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.common.PremiumBonusApplier — DECLARES_METHOD → gui.shared.gui_items.processors.common.PremiumBonusApplier._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.PremiumBonusApplier — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.common.Processor._Processor__confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.common.Processor._Processor__validate (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.common.Processor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.common.Processor._getResCodeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.common.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.common.Processor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.common.Processor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.common.Processor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.common.Processor.addPlugin (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.common.Processor.addPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.common.Processor.getPluginsByType (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.common.Processor.request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Processor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.common.REQ_CRITERIA — DECLARES_METHOD → gui.shared.gui_items.processors.common.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA — DECLARES_METHOD → gui.shared.gui_items.processors.common.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA — DECLARES_METHOD → gui.shared.gui_items.processors.common.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA — DECLARES_METHOD → gui.shared.gui_items.processors.common.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA — DECLARES_METHOD → gui.shared.gui_items.processors.common.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA — DECLARES_METHOD → gui.shared.gui_items.processors.common.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA — DECLARES_METHOD → gui.shared.gui_items.processors.common.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getResource (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.processors.common.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.common.TankmanBerthsBuyer — DECLARES_METHOD → gui.shared.gui_items.processors.common.TankmanBerthsBuyer._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.TankmanBerthsBuyer — DECLARES_METHOD → gui.shared.gui_items.processors.common.TankmanBerthsBuyer._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.TankmanBerthsBuyer — DECLARES_METHOD → gui.shared.gui_items.processors.common.TankmanBerthsBuyer._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.TankmanBerthsBuyer — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.UseCrewBookProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.common.UseCrewBookProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.UseCrewBookProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.common.UseCrewBookProcessor._makeSuccessData (Runtime class dictionary)
- gui.shared.gui_items.processors.common.UseCrewBookProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.common.UseCrewBookProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.UseCrewBookProcessor — INHERITS → gui.shared.gui_items.processors.GroupedRequestProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.VehicleChangeNation — DECLARES_METHOD → gui.shared.gui_items.processors.common.VehicleChangeNation._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.VehicleChangeNation — DECLARES_METHOD → gui.shared.gui_items.processors.common.VehicleChangeNation._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.VehicleChangeNation — DECLARES_METHOD → gui.shared.gui_items.processors.common.VehicleChangeNation._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.VehicleChangeNation — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common._MapsBlackListSelector — DECLARES_METHOD → gui.shared.gui_items.processors.common._MapsBlackListSelector._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common._MapsBlackListSelector — DECLARES_METHOD → gui.shared.gui_items.processors.common._MapsBlackListSelector._getMessagePrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.common._MapsBlackListSelector — DECLARES_METHOD → gui.shared.gui_items.processors.common._MapsBlackListSelector._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common._MapsBlackListSelector — DECLARES_METHOD → gui.shared.gui_items.processors.common._MapsBlackListSelector._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common._MapsBlackListSelector — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.processors.common — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.gui_items.processors.common — IMPORTS → copy (Runtime module namespace reference)
- gui.shared.gui_items.processors.common — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.shared.gui_items.processors.common — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.processors.common — IMPORTS → gui.shared.formatters.icons (Runtime module namespace reference)
- gui.shared.gui_items.processors.common — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.shared.gui_items.processors.common — IMPORTS → gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- gui.shared.gui_items.processors.common — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.processors.common — IMPORTS → logging (Runtime module namespace reference)
- gui.shared.gui_items.processors.common — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:14Z | runtime_introspection | Read-only REPL inventory: 435 symbols and 428 relationships.
