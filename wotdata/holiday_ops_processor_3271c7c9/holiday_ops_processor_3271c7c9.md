# holiday_ops.processor runtime API

- Module: holiday_ops.processor
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:24Z
- Symbols: 271
- Resources: 0

## Runtime symbols

### holiday_ops.processor

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 78, 
  "attribute_names": [
    "AccountCommands", 
    "ApplyHOCoinProcessor", 
    "ApplyVehicleDiscountProcessor", 
    "BaseFestivityProcessor", 
    "BigWorld", 
    "BuyCelebrityQuestProcessor", 
    "BuyCoinsCountValidator", 
    "BuyHOCoinProcessor", 
    "BuyMarketplaceItemProcessor", 
    "BuyMasteryRewardProcessor", 
    "BuyObjectLevel", 
    "BuySackProcessor", 
    "CollectingResourcesProcessor", 
    "CommandsProcessor", 
    "ConvertResourcesProcessor", 
    "CurrentHOConstants", 
    "GUI_ITEM_TYPE", 
    "GeneralConfig", 
    "HOCurrency", 
    "HOLootBoxOpenProcessor", 
    "HOQuestAchievesFormatter", 
    "HO_CURRENCY_IDX_TO_NAME", 
    "HO_CURRENCY_NAME_TO_IDX", 
    "HangToyProcessor", 
    "ICustomizationService", 
    "IFestivityFactory", 
    "IHolidayOpsController", 
    "IItemsCache", 
    "ISystemMessages", 
    "NOTIFICATION_RARITY_RANGE", 
    "NotificationPriorityLevel", 
    "PiggyBankRewardsProcessor", 
    "Processor", 
    "R", 
    "Rarity", 
    "ResourceEnoughValidator", 
    "ResourceTypeValidator", 
    "SCH_CLIENT_MSG_TYPE", 
    "SM_TYPE", 
    "SackLevelValidator", 
    "SetHangarNameProcessor", 
    "SyncValidator", 
    "SystemMessages", 
    "TOY_USUAL_TYPES", 
    "ToyHangValidator", 
    "_BuyProcessor", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "bonusChecker", 
    "calcMarketplaceItemDiscount", 
    "dependency", 
    "getCoinPrice", 
    "getHOMarketplaceConfig", 
    "getMergedBonusesFromDicts", 
    "getNextCollectingDescr", 
    "getObjectByType", 
    "ho_account_commands", 
    "holiday_ops", 
    "isExtraCollectingAvailable", 
    "logging", 
    "makeError", 
    "makeI18nError", 
    "makeSuccess", 
    "plugins", 
    "pushHOAttached3DRewardsMessage", 
    "showDiscountDialog", 
    "showFullscreenConfirmDialog", 
    "showResourcesConvertDialog", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### holiday_ops.processor.ApplyHOCoinProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_errorHandler"
  ], 
  "bases": [
    "holiday_ops.processor.HOLootBoxOpenProcessor"
  ]
}

### holiday_ops.processor.ApplyHOCoinProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ApplyHOCoinProcessor"
}

### holiday_ops.processor.ApplyVehicleDiscountProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_CUSTOM_ERRORS_MAP", 
    "_errorHandler", 
    "_festivityFactory", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### holiday_ops.processor.ApplyVehicleDiscountProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ApplyVehicleDiscountProcessor"
}

### holiday_ops.processor.ApplyVehicleDiscountProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ApplyVehicleDiscountProcessor"
}

### holiday_ops.processor.BaseFestivityProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_perform", 
    "setCommandProxy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.processor.BaseFestivityProcessor._perform

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.BaseFestivityProcessor"
}

### holiday_ops.processor.BaseFestivityProcessor.setCommandProxy

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.BaseFestivityProcessor"
}

### holiday_ops.processor.BuyCelebrityQuestProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_festivityFactory", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "holiday_ops.processor._BuyProcessor"
  ]
}

### holiday_ops.processor.BuyCelebrityQuestProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.BuyCelebrityQuestProcessor"
}

### holiday_ops.processor.BuyCelebrityQuestProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.BuyCelebrityQuestProcessor"
}

### holiday_ops.processor.BuyCoinsCountValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

### holiday_ops.processor.BuyCoinsCountValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.BuyCoinsCountValidator"
}

### holiday_ops.processor.BuyHOCoinProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_errorHandler", 
    "_festivityFactory", 
    "_request", 
    "_successHandler", 
    "_systemMessages"
  ], 
  "bases": [
    "holiday_ops.processor._BuyProcessor"
  ]
}

### holiday_ops.processor.BuyHOCoinProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.BuyHOCoinProcessor"
}

### holiday_ops.processor.BuyHOCoinProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.BuyHOCoinProcessor"
}

### holiday_ops.processor.BuyHOCoinProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.BuyHOCoinProcessor"
}

### holiday_ops.processor.BuyMarketplaceItemProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BuyMarketplaceItemProcessor__systemMessages", 
    "_errorHandler", 
    "_festivityFactory", 
    "_itemsCache", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "holiday_ops.processor._BuyProcessor"
  ]
}

### holiday_ops.processor.BuyMarketplaceItemProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.BuyMarketplaceItemProcessor"
}

### holiday_ops.processor.BuyMarketplaceItemProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.BuyMarketplaceItemProcessor"
}

### holiday_ops.processor.BuyMarketplaceItemProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.BuyMarketplaceItemProcessor"
}

### holiday_ops.processor.BuyMasteryRewardProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_festivityFactory", 
    "_request"
  ], 
  "bases": [
    "holiday_ops.processor._BuyProcessor"
  ]
}

### holiday_ops.processor.BuyMasteryRewardProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.BuyMasteryRewardProcessor"
}

### holiday_ops.processor.BuyObjectLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_errorHandler", 
    "_festivityFactory", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### holiday_ops.processor.BuyObjectLevel._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.BuyObjectLevel"
}

### holiday_ops.processor.BuyObjectLevel._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.BuyObjectLevel"
}

### holiday_ops.processor.BuyObjectLevel._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.BuyObjectLevel"
}

### holiday_ops.processor.BuySackProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_festivityFactory", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "holiday_ops.processor._BuyProcessor"
  ]
}

### holiday_ops.processor.BuySackProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.BuySackProcessor"
}

### holiday_ops.processor.BuySackProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.BuySackProcessor"
}

### holiday_ops.processor.CollectingResourcesProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_CollectingResourcesProcessor__systemMessages", 
    "_errorHandler", 
    "_festivityFactory", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### holiday_ops.processor.CollectingResourcesProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.CollectingResourcesProcessor"
}

### holiday_ops.processor.CollectingResourcesProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.CollectingResourcesProcessor"
}

### holiday_ops.processor.CollectingResourcesProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.CollectingResourcesProcessor"
}

### holiday_ops.processor.CommandsProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "addResource", 
    "addToys", 
    "applyVariadicDiscount", 
    "buyCelebrityQuest", 
    "buyMarketplaceItem", 
    "buyMasteryReward", 
    "buyNyCoins", 
    "buyObjectLevel", 
    "buySack", 
    "chooseXPBonus", 
    "collectResources", 
    "convertResources", 
    "getNYPiggyBankRewards", 
    "hangToy", 
    "sendSeen", 
    "setHangarName"
  ], 
  "bases": [
    "festivity.base.BaseFestivityProcessor"
  ]
}

### holiday_ops.processor.CommandsProcessor.addResource

- Kind: method
- Signature: (self, count, resType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

### holiday_ops.processor.CommandsProcessor.addToys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

### holiday_ops.processor.CommandsProcessor.applyVariadicDiscount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

### holiday_ops.processor.CommandsProcessor.buyCelebrityQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

### holiday_ops.processor.CommandsProcessor.buyMarketplaceItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

### holiday_ops.processor.CommandsProcessor.buyMasteryReward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

### holiday_ops.processor.CommandsProcessor.buyNyCoins

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

### holiday_ops.processor.CommandsProcessor.buyObjectLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

### holiday_ops.processor.CommandsProcessor.buySack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

### holiday_ops.processor.CommandsProcessor.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

### holiday_ops.processor.CommandsProcessor.collectResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

### holiday_ops.processor.CommandsProcessor.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

### holiday_ops.processor.CommandsProcessor.getNYPiggyBankRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

### holiday_ops.processor.CommandsProcessor.hangToy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

### holiday_ops.processor.CommandsProcessor.sendSeen

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

### holiday_ops.processor.CommandsProcessor.setHangarName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

### holiday_ops.processor.ConvertResourcesProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ConvertResourcesProcessor__systemMessages", 
    "_errorHandler", 
    "_festivityFactory", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### holiday_ops.processor.ConvertResourcesProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ConvertResourcesProcessor"
}

### holiday_ops.processor.ConvertResourcesProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ConvertResourcesProcessor"
}

### holiday_ops.processor.ConvertResourcesProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ConvertResourcesProcessor"
}

### holiday_ops.processor.CurrentHOConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ARCHIVE_PDATA_KEY", 
    "ARCHIVE_YEAR_KEY", 
    "PDATA_KEY", 
    "TOYS", 
    "TOY_BONUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.processor.GUI_ITEM_TYPE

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

### holiday_ops.processor.GeneralConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "calculateAtmosphereLevel", 
    "calculateInitialValueByReceived", 
    "calculateLevelByPoints", 
    "calculateReceivedValueByInitial", 
    "getAtmosphereLevelLimits", 
    "getAtmosphereProgress", 
    "getEventEndTime", 
    "getEventStartTime", 
    "getFriendServiceEnabled", 
    "getFriendServiceRequestDelay", 
    "getHangarNameRerollToken", 
    "getHangarNameSetToken", 
    "getMaxLevelLimit", 
    "getMaxNameDescriptionID", 
    "getMaxNameTitleID", 
    "getRandomNameIDs", 
    "getResourceConverterCoefficients", 
    "getSurpriseToken", 
    "getTokenExpiryTime", 
    "makeHangarNameMask", 
    "parseHangarNameMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.processor.GeneralConfig.calculateAtmosphereLevel

- Kind: method
- Signature: (self, atmPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

### holiday_ops.processor.GeneralConfig.calculateInitialValueByReceived

- Kind: method
- Signature: (self, receivedValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

### holiday_ops.processor.GeneralConfig.calculateLevelByPoints

- Kind: method
- Signature: (self, totalPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

### holiday_ops.processor.GeneralConfig.calculateReceivedValueByInitial

- Kind: method
- Signature: (self, initialValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

### holiday_ops.processor.GeneralConfig.getAtmosphereLevelLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

### holiday_ops.processor.GeneralConfig.getAtmosphereProgress

- Kind: method
- Signature: (self, totalPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

### holiday_ops.processor.GeneralConfig.getEventEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

### holiday_ops.processor.GeneralConfig.getEventStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

### holiday_ops.processor.GeneralConfig.getFriendServiceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

### holiday_ops.processor.GeneralConfig.getFriendServiceRequestDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

### holiday_ops.processor.GeneralConfig.getHangarNameRerollToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

### holiday_ops.processor.GeneralConfig.getHangarNameSetToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

### holiday_ops.processor.GeneralConfig.getMaxLevelLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

### holiday_ops.processor.GeneralConfig.getMaxNameDescriptionID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

### holiday_ops.processor.GeneralConfig.getMaxNameTitleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

### holiday_ops.processor.GeneralConfig.getRandomNameIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

### holiday_ops.processor.GeneralConfig.getResourceConverterCoefficients

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

### holiday_ops.processor.GeneralConfig.getSurpriseToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

### holiday_ops.processor.GeneralConfig.getTokenExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

### holiday_ops.processor.GeneralConfig.makeHangarNameMask

- Kind: method
- Signature: (titleID, descriptionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

### holiday_ops.processor.GeneralConfig.parseHangarNameMask

- Kind: method
- Signature: (hangarNameMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

### holiday_ops.processor.HOCurrency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "AMBER", 
    "CRYSTAL", 
    "EMERALD", 
    "IRON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.processor.HOLootBoxOpenProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_HOLootBoxOpenProcessor__customizationService", 
    "_HOLootBoxOpenProcessor__hoController", 
    "_HOLootBoxOpenProcessor__systemMessages", 
    "_errorHandler", 
    "_getAttachments", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### holiday_ops.processor.HOLootBoxOpenProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.HOLootBoxOpenProcessor"
}

### holiday_ops.processor.HOLootBoxOpenProcessor._getAttachments

- Kind: method
- Signature: (ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.HOLootBoxOpenProcessor"
}

### holiday_ops.processor.HOLootBoxOpenProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.HOLootBoxOpenProcessor"
}

### holiday_ops.processor.HOLootBoxOpenProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.HOLootBoxOpenProcessor"
}

### holiday_ops.processor.HOQuestAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_processHOTokens", 
    "getFormattedAchieves"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

### holiday_ops.processor.HOQuestAchievesFormatter._processHOTokens

- Kind: method
- Signature: (cls, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.HOQuestAchievesFormatter"
}

### holiday_ops.processor.HOQuestAchievesFormatter.getFormattedAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.HOQuestAchievesFormatter"
}

### holiday_ops.processor.HangToyProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_festivityFactory", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### holiday_ops.processor.HangToyProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.HangToyProcessor"
}

### holiday_ops.processor.HangToyProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.HangToyProcessor"
}

### holiday_ops.processor.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.processor.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

### holiday_ops.processor.IFestivityFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getController", 
    "getProcessor", 
    "getRequester"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.processor.IFestivityFactory.getController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IFestivityFactory"
}

### holiday_ops.processor.IFestivityFactory.getProcessor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IFestivityFactory"
}

### holiday_ops.processor.IFestivityFactory.getRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IFestivityFactory"
}

### holiday_ops.processor.IHolidayOpsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 69, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

### holiday_ops.processor.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

### holiday_ops.processor.IItemsCache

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

### holiday_ops.processor.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.processor.IItemsCache"
}

### holiday_ops.processor.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IItemsCache"
}

### holiday_ops.processor.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IItemsCache"
}

### holiday_ops.processor.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.processor.IItemsCache"
}

### holiday_ops.processor.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IItemsCache"
}

### holiday_ops.processor.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.IItemsCache"
}

### holiday_ops.processor.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.processor.IItemsCache"
}

### holiday_ops.processor.ISystemMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.processor.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ISystemMessages"
}

### holiday_ops.processor.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ISystemMessages"
}

### holiday_ops.processor.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.processor.ISystemMessages"
}

### holiday_ops.processor.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ISystemMessages"
}

### holiday_ops.processor.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ISystemMessages"
}

### holiday_ops.processor.NotificationPriorityLevel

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

### holiday_ops.processor.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.NotificationPriorityLevel"
}

### holiday_ops.processor.PiggyBankRewardsProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_PiggyBankRewardsProcessor__festivityFactory", 
    "_errorHandler", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### holiday_ops.processor.PiggyBankRewardsProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.PiggyBankRewardsProcessor"
}

### holiday_ops.processor.PiggyBankRewardsProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.PiggyBankRewardsProcessor"
}

### holiday_ops.processor.Processor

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

### holiday_ops.processor.Processor._Processor__confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.Processor"
}

### holiday_ops.processor.Processor._Processor__validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.Processor"
}

### holiday_ops.processor.Processor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.Processor"
}

### holiday_ops.processor.Processor._getResCodeHandler

- Kind: method
- Signature: (self, code, baseHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.Processor"
}

### holiday_ops.processor.Processor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.Processor"
}

### holiday_ops.processor.Processor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.Processor"
}

### holiday_ops.processor.Processor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.Processor"
}

### holiday_ops.processor.Processor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.Processor"
}

### holiday_ops.processor.Processor.addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.Processor"
}

### holiday_ops.processor.Processor.addPlugins

- Kind: method
- Signature: (self, plugins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.Processor"
}

### holiday_ops.processor.Processor.getPluginsByType

- Kind: method
- Signature: (self, pluginType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.Processor"
}

### holiday_ops.processor.Processor.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.Processor"
}

### holiday_ops.processor.Rarity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "EPIC", 
    "FILTERABLE", 
    "LEGENDARY", 
    "RARE", 
    "UI_EFFECT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.processor.ResourceEnoughValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

### holiday_ops.processor.ResourceEnoughValidator._validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ResourceEnoughValidator"
}

### holiday_ops.processor.ResourceTypeValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

### holiday_ops.processor.ResourceTypeValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ResourceTypeValidator"
}

### holiday_ops.processor.SCH_CLIENT_MSG_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.SCH_CLIENT_MSG_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### holiday_ops.processor.SackLevelValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

### holiday_ops.processor.SackLevelValidator._validate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.SackLevelValidator"
}

### holiday_ops.processor.SetHangarNameProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_SetHangarNameProcessor__festivityFactory", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### holiday_ops.processor.SetHangarNameProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.SetHangarNameProcessor"
}

### holiday_ops.processor.SyncValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_validate", 
    "validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.ProcessorPlugin"
  ]
}

### holiday_ops.processor.SyncValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.SyncValidator"
}

### holiday_ops.processor.SyncValidator.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.SyncValidator"
}

### holiday_ops.processor.ToyHangValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

### holiday_ops.processor.ToyHangValidator._validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor.ToyHangValidator"
}

### holiday_ops.processor._BuyProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_errorHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### holiday_ops.processor._BuyProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.processor._BuyProcessor"
}

### holiday_ops.processor._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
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
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "logging.RootLogger"
}

### holiday_ops.processor.bonusChecker

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.processor.calcMarketplaceItemDiscount

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.processor.getCoinPrice

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.processor.getHOMarketplaceConfig

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.processor.getMergedBonusesFromDicts

- Kind: function
- Signature: (bonusesList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.processor.getNextCollectingDescr

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.processor.getObjectByType

- Kind: function
- Signature: (slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.processor.isExtraCollectingAvailable

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.processor.makeError

- Kind: function
- Signature: (userMsg=, msgType=Error, auxData=, msgData=, msgPriority=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.processor.makeI18nError

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.processor.makeSuccess

- Kind: function
- Signature: (userMsg=, msgType=Information, auxData=, msgData=, msgPriority=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.processor.pushHOAttached3DRewardsMessage

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.processor.showDiscountDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.processor.showFullscreenConfirmDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.processor.showResourcesConvertDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.processor.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.processor.viewvalues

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

- holiday_ops.processor.ApplyHOCoinProcessor — DECLARES_METHOD → holiday_ops.processor.ApplyHOCoinProcessor._errorHandler (Runtime class dictionary)
- holiday_ops.processor.ApplyHOCoinProcessor — INHERITS → holiday_ops.processor.HOLootBoxOpenProcessor (Runtime class __bases__)
- holiday_ops.processor.ApplyVehicleDiscountProcessor — DECLARES_METHOD → holiday_ops.processor.ApplyVehicleDiscountProcessor._errorHandler (Runtime class dictionary)
- holiday_ops.processor.ApplyVehicleDiscountProcessor — DECLARES_METHOD → holiday_ops.processor.ApplyVehicleDiscountProcessor._request (Runtime class dictionary)
- holiday_ops.processor.ApplyVehicleDiscountProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- holiday_ops.processor.BaseFestivityProcessor — DECLARES_METHOD → holiday_ops.processor.BaseFestivityProcessor._perform (Runtime class dictionary)
- holiday_ops.processor.BaseFestivityProcessor — DECLARES_METHOD → holiday_ops.processor.BaseFestivityProcessor.setCommandProxy (Runtime class dictionary)
- holiday_ops.processor.BaseFestivityProcessor — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.processor.BuyCelebrityQuestProcessor — DECLARES_METHOD → holiday_ops.processor.BuyCelebrityQuestProcessor._request (Runtime class dictionary)
- holiday_ops.processor.BuyCelebrityQuestProcessor — DECLARES_METHOD → holiday_ops.processor.BuyCelebrityQuestProcessor._successHandler (Runtime class dictionary)
- holiday_ops.processor.BuyCelebrityQuestProcessor — INHERITS → holiday_ops.processor._BuyProcessor (Runtime class __bases__)
- holiday_ops.processor.BuyCoinsCountValidator — DECLARES_METHOD → holiday_ops.processor.BuyCoinsCountValidator._validate (Runtime class dictionary)
- holiday_ops.processor.BuyCoinsCountValidator — INHERITS → gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- holiday_ops.processor.BuyHOCoinProcessor — DECLARES_METHOD → holiday_ops.processor.BuyHOCoinProcessor._errorHandler (Runtime class dictionary)
- holiday_ops.processor.BuyHOCoinProcessor — DECLARES_METHOD → holiday_ops.processor.BuyHOCoinProcessor._request (Runtime class dictionary)
- holiday_ops.processor.BuyHOCoinProcessor — DECLARES_METHOD → holiday_ops.processor.BuyHOCoinProcessor._successHandler (Runtime class dictionary)
- holiday_ops.processor.BuyHOCoinProcessor — INHERITS → holiday_ops.processor._BuyProcessor (Runtime class __bases__)
- holiday_ops.processor.BuyMarketplaceItemProcessor — DECLARES_METHOD → holiday_ops.processor.BuyMarketplaceItemProcessor._errorHandler (Runtime class dictionary)
- holiday_ops.processor.BuyMarketplaceItemProcessor — DECLARES_METHOD → holiday_ops.processor.BuyMarketplaceItemProcessor._request (Runtime class dictionary)
- holiday_ops.processor.BuyMarketplaceItemProcessor — DECLARES_METHOD → holiday_ops.processor.BuyMarketplaceItemProcessor._successHandler (Runtime class dictionary)
- holiday_ops.processor.BuyMarketplaceItemProcessor — INHERITS → holiday_ops.processor._BuyProcessor (Runtime class __bases__)
- holiday_ops.processor.BuyMasteryRewardProcessor — DECLARES_METHOD → holiday_ops.processor.BuyMasteryRewardProcessor._request (Runtime class dictionary)
- holiday_ops.processor.BuyMasteryRewardProcessor — INHERITS → holiday_ops.processor._BuyProcessor (Runtime class __bases__)
- holiday_ops.processor.BuyObjectLevel — DECLARES_METHOD → holiday_ops.processor.BuyObjectLevel._errorHandler (Runtime class dictionary)
- holiday_ops.processor.BuyObjectLevel — DECLARES_METHOD → holiday_ops.processor.BuyObjectLevel._request (Runtime class dictionary)
- holiday_ops.processor.BuyObjectLevel — DECLARES_METHOD → holiday_ops.processor.BuyObjectLevel._successHandler (Runtime class dictionary)
- holiday_ops.processor.BuyObjectLevel — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- holiday_ops.processor.BuySackProcessor — DECLARES_METHOD → holiday_ops.processor.BuySackProcessor._request (Runtime class dictionary)
- holiday_ops.processor.BuySackProcessor — DECLARES_METHOD → holiday_ops.processor.BuySackProcessor._successHandler (Runtime class dictionary)
- holiday_ops.processor.BuySackProcessor — INHERITS → holiday_ops.processor._BuyProcessor (Runtime class __bases__)
- holiday_ops.processor.CollectingResourcesProcessor — DECLARES_METHOD → holiday_ops.processor.CollectingResourcesProcessor._errorHandler (Runtime class dictionary)
- holiday_ops.processor.CollectingResourcesProcessor — DECLARES_METHOD → holiday_ops.processor.CollectingResourcesProcessor._request (Runtime class dictionary)
- holiday_ops.processor.CollectingResourcesProcessor — DECLARES_METHOD → holiday_ops.processor.CollectingResourcesProcessor._successHandler (Runtime class dictionary)
- holiday_ops.processor.CollectingResourcesProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- holiday_ops.processor.CommandsProcessor — DECLARES_METHOD → holiday_ops.processor.CommandsProcessor.addResource (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor — DECLARES_METHOD → holiday_ops.processor.CommandsProcessor.addToys (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor — DECLARES_METHOD → holiday_ops.processor.CommandsProcessor.applyVariadicDiscount (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor — DECLARES_METHOD → holiday_ops.processor.CommandsProcessor.buyCelebrityQuest (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor — DECLARES_METHOD → holiday_ops.processor.CommandsProcessor.buyMarketplaceItem (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor — DECLARES_METHOD → holiday_ops.processor.CommandsProcessor.buyMasteryReward (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor — DECLARES_METHOD → holiday_ops.processor.CommandsProcessor.buyNyCoins (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor — DECLARES_METHOD → holiday_ops.processor.CommandsProcessor.buyObjectLevel (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor — DECLARES_METHOD → holiday_ops.processor.CommandsProcessor.buySack (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor — DECLARES_METHOD → holiday_ops.processor.CommandsProcessor.chooseXPBonus (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor — DECLARES_METHOD → holiday_ops.processor.CommandsProcessor.collectResources (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor — DECLARES_METHOD → holiday_ops.processor.CommandsProcessor.convertResources (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor — DECLARES_METHOD → holiday_ops.processor.CommandsProcessor.getNYPiggyBankRewards (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor — DECLARES_METHOD → holiday_ops.processor.CommandsProcessor.hangToy (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor — DECLARES_METHOD → holiday_ops.processor.CommandsProcessor.sendSeen (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor — DECLARES_METHOD → holiday_ops.processor.CommandsProcessor.setHangarName (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor — INHERITS → festivity.base.BaseFestivityProcessor (Runtime class __bases__)
- holiday_ops.processor.ConvertResourcesProcessor — DECLARES_METHOD → holiday_ops.processor.ConvertResourcesProcessor._errorHandler (Runtime class dictionary)
- holiday_ops.processor.ConvertResourcesProcessor — DECLARES_METHOD → holiday_ops.processor.ConvertResourcesProcessor._request (Runtime class dictionary)
- holiday_ops.processor.ConvertResourcesProcessor — DECLARES_METHOD → holiday_ops.processor.ConvertResourcesProcessor._successHandler (Runtime class dictionary)
- holiday_ops.processor.ConvertResourcesProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- holiday_ops.processor.CurrentHOConstants — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.processor.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.processor.GeneralConfig — DECLARES_METHOD → holiday_ops.processor.GeneralConfig.calculateAtmosphereLevel (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig — DECLARES_METHOD → holiday_ops.processor.GeneralConfig.calculateInitialValueByReceived (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig — DECLARES_METHOD → holiday_ops.processor.GeneralConfig.calculateLevelByPoints (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig — DECLARES_METHOD → holiday_ops.processor.GeneralConfig.calculateReceivedValueByInitial (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig — DECLARES_METHOD → holiday_ops.processor.GeneralConfig.getAtmosphereLevelLimits (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig — DECLARES_METHOD → holiday_ops.processor.GeneralConfig.getAtmosphereProgress (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig — DECLARES_METHOD → holiday_ops.processor.GeneralConfig.getEventEndTime (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig — DECLARES_METHOD → holiday_ops.processor.GeneralConfig.getEventStartTime (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig — DECLARES_METHOD → holiday_ops.processor.GeneralConfig.getFriendServiceEnabled (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig — DECLARES_METHOD → holiday_ops.processor.GeneralConfig.getFriendServiceRequestDelay (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig — DECLARES_METHOD → holiday_ops.processor.GeneralConfig.getHangarNameRerollToken (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig — DECLARES_METHOD → holiday_ops.processor.GeneralConfig.getHangarNameSetToken (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig — DECLARES_METHOD → holiday_ops.processor.GeneralConfig.getMaxLevelLimit (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig — DECLARES_METHOD → holiday_ops.processor.GeneralConfig.getMaxNameDescriptionID (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig — DECLARES_METHOD → holiday_ops.processor.GeneralConfig.getMaxNameTitleID (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig — DECLARES_METHOD → holiday_ops.processor.GeneralConfig.getRandomNameIDs (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig — DECLARES_METHOD → holiday_ops.processor.GeneralConfig.getResourceConverterCoefficients (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig — DECLARES_METHOD → holiday_ops.processor.GeneralConfig.getSurpriseToken (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig — DECLARES_METHOD → holiday_ops.processor.GeneralConfig.getTokenExpiryTime (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig — DECLARES_METHOD → holiday_ops.processor.GeneralConfig.makeHangarNameMask (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig — DECLARES_METHOD → holiday_ops.processor.GeneralConfig.parseHangarNameMask (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.processor.HOCurrency — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.processor.HOLootBoxOpenProcessor — DECLARES_METHOD → holiday_ops.processor.HOLootBoxOpenProcessor._errorHandler (Runtime class dictionary)
- holiday_ops.processor.HOLootBoxOpenProcessor — DECLARES_METHOD → holiday_ops.processor.HOLootBoxOpenProcessor._getAttachments (Runtime class dictionary)
- holiday_ops.processor.HOLootBoxOpenProcessor — DECLARES_METHOD → holiday_ops.processor.HOLootBoxOpenProcessor._request (Runtime class dictionary)
- holiday_ops.processor.HOLootBoxOpenProcessor — DECLARES_METHOD → holiday_ops.processor.HOLootBoxOpenProcessor._successHandler (Runtime class dictionary)
- holiday_ops.processor.HOLootBoxOpenProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- holiday_ops.processor.HOQuestAchievesFormatter — DECLARES_METHOD → holiday_ops.processor.HOQuestAchievesFormatter._processHOTokens (Runtime class dictionary)
- holiday_ops.processor.HOQuestAchievesFormatter — DECLARES_METHOD → holiday_ops.processor.HOQuestAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- holiday_ops.processor.HOQuestAchievesFormatter — INHERITS → messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- holiday_ops.processor.HangToyProcessor — DECLARES_METHOD → holiday_ops.processor.HangToyProcessor._errorHandler (Runtime class dictionary)
- holiday_ops.processor.HangToyProcessor — DECLARES_METHOD → holiday_ops.processor.HangToyProcessor._request (Runtime class dictionary)
- holiday_ops.processor.HangToyProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.buyItems (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.closeCustomization (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.createCtx (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.destroyCtx (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.fini (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.getAnchorParams (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.getCamouflages (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.getCtx (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.getHightlighter (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.getItemByCD (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.getItemByID (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.getItems (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.getPaints (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.getSelectionMode (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.getStyles (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.highlightRegions (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.init (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.isRegionSelected (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.resetHighlighting (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.selectRegions (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.sellItem (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.setDOFenabled (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.setDOFparams (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.showCustomization (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.startHighlighter (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.stopHighlighter (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_METHOD → holiday_ops.processor.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService — DECLARES_PROPERTY → holiday_ops.processor.ICustomizationService.isOver3dScene (Runtime property descriptor)
- holiday_ops.processor.ICustomizationService — DECLARES_PROPERTY → holiday_ops.processor.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- holiday_ops.processor.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.processor.IFestivityFactory — DECLARES_METHOD → holiday_ops.processor.IFestivityFactory.getController (Runtime class dictionary)
- holiday_ops.processor.IFestivityFactory — DECLARES_METHOD → holiday_ops.processor.IFestivityFactory.getProcessor (Runtime class dictionary)
- holiday_ops.processor.IFestivityFactory — DECLARES_METHOD → holiday_ops.processor.IFestivityFactory.getRequester (Runtime class dictionary)
- holiday_ops.processor.IFestivityFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_METHOD → holiday_ops.processor.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.processor.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.processor.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.processor.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.processor.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.processor.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.processor.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.processor.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.processor.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.processor.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.processor.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.processor.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.processor.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.processor.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.processor.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.processor.IItemsCache — DECLARES_METHOD → holiday_ops.processor.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.processor.IItemsCache — DECLARES_METHOD → holiday_ops.processor.IItemsCache.init (Runtime class dictionary)
- holiday_ops.processor.IItemsCache — DECLARES_METHOD → holiday_ops.processor.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.processor.IItemsCache — DECLARES_METHOD → holiday_ops.processor.IItemsCache.update (Runtime class dictionary)
- holiday_ops.processor.IItemsCache — DECLARES_PROPERTY → holiday_ops.processor.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.processor.IItemsCache — DECLARES_PROPERTY → holiday_ops.processor.IItemsCache.items (Runtime property descriptor)
- holiday_ops.processor.IItemsCache — DECLARES_PROPERTY → holiday_ops.processor.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.processor.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.processor.ISystemMessages — DECLARES_METHOD → holiday_ops.processor.ISystemMessages.destroy (Runtime class dictionary)
- holiday_ops.processor.ISystemMessages — DECLARES_METHOD → holiday_ops.processor.ISystemMessages.init (Runtime class dictionary)
- holiday_ops.processor.ISystemMessages — DECLARES_METHOD → holiday_ops.processor.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- holiday_ops.processor.ISystemMessages — DECLARES_METHOD → holiday_ops.processor.ISystemMessages.pushMessage (Runtime class dictionary)
- holiday_ops.processor.ISystemMessages — DECLARES_PROPERTY → holiday_ops.processor.ISystemMessages.proto (Runtime property descriptor)
- holiday_ops.processor.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.processor.NotificationPriorityLevel — DECLARES_METHOD → holiday_ops.processor.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- holiday_ops.processor.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.processor.PiggyBankRewardsProcessor — DECLARES_METHOD → holiday_ops.processor.PiggyBankRewardsProcessor._errorHandler (Runtime class dictionary)
- holiday_ops.processor.PiggyBankRewardsProcessor — DECLARES_METHOD → holiday_ops.processor.PiggyBankRewardsProcessor._request (Runtime class dictionary)
- holiday_ops.processor.PiggyBankRewardsProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- holiday_ops.processor.Processor — DECLARES_METHOD → holiday_ops.processor.Processor._Processor__confirm (Runtime class dictionary)
- holiday_ops.processor.Processor — DECLARES_METHOD → holiday_ops.processor.Processor._Processor__validate (Runtime class dictionary)
- holiday_ops.processor.Processor — DECLARES_METHOD → holiday_ops.processor.Processor._errorHandler (Runtime class dictionary)
- holiday_ops.processor.Processor — DECLARES_METHOD → holiday_ops.processor.Processor._getResCodeHandler (Runtime class dictionary)
- holiday_ops.processor.Processor — DECLARES_METHOD → holiday_ops.processor.Processor._lockedVehicleHandler (Runtime class dictionary)
- holiday_ops.processor.Processor — DECLARES_METHOD → holiday_ops.processor.Processor._request (Runtime class dictionary)
- holiday_ops.processor.Processor — DECLARES_METHOD → holiday_ops.processor.Processor._response (Runtime class dictionary)
- holiday_ops.processor.Processor — DECLARES_METHOD → holiday_ops.processor.Processor._successHandler (Runtime class dictionary)
- holiday_ops.processor.Processor — DECLARES_METHOD → holiday_ops.processor.Processor.addPlugin (Runtime class dictionary)
- holiday_ops.processor.Processor — DECLARES_METHOD → holiday_ops.processor.Processor.addPlugins (Runtime class dictionary)
- holiday_ops.processor.Processor — DECLARES_METHOD → holiday_ops.processor.Processor.getPluginsByType (Runtime class dictionary)
- holiday_ops.processor.Processor — DECLARES_METHOD → holiday_ops.processor.Processor.request (Runtime class dictionary)
- holiday_ops.processor.Processor — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.processor.Rarity — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.processor.ResourceEnoughValidator — DECLARES_METHOD → holiday_ops.processor.ResourceEnoughValidator._validate (Runtime class dictionary)
- holiday_ops.processor.ResourceEnoughValidator — INHERITS → gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- holiday_ops.processor.ResourceTypeValidator — DECLARES_METHOD → holiday_ops.processor.ResourceTypeValidator._validate (Runtime class dictionary)
- holiday_ops.processor.ResourceTypeValidator — INHERITS → gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- holiday_ops.processor.SCH_CLIENT_MSG_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- holiday_ops.processor.SCH_CLIENT_MSG_TYPE — INHERITS → messenger.m_constants.SCH_CLIENT_MSG_TYPE (Runtime class __bases__)
- holiday_ops.processor.SackLevelValidator — DECLARES_METHOD → holiday_ops.processor.SackLevelValidator._validate (Runtime class dictionary)
- holiday_ops.processor.SackLevelValidator — INHERITS → gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- holiday_ops.processor.SetHangarNameProcessor — DECLARES_METHOD → holiday_ops.processor.SetHangarNameProcessor._request (Runtime class dictionary)
- holiday_ops.processor.SetHangarNameProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- holiday_ops.processor.SyncValidator — DECLARES_METHOD → holiday_ops.processor.SyncValidator._validate (Runtime class dictionary)
- holiday_ops.processor.SyncValidator — DECLARES_METHOD → holiday_ops.processor.SyncValidator.validate (Runtime class dictionary)
- holiday_ops.processor.SyncValidator — INHERITS → gui.shared.gui_items.processors.plugins.ProcessorPlugin (Runtime class __bases__)
- holiday_ops.processor.ToyHangValidator — DECLARES_METHOD → holiday_ops.processor.ToyHangValidator._validate (Runtime class dictionary)
- holiday_ops.processor.ToyHangValidator — INHERITS → gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- holiday_ops.processor._BuyProcessor — DECLARES_METHOD → holiday_ops.processor._BuyProcessor._errorHandler (Runtime class dictionary)
- holiday_ops.processor._BuyProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- holiday_ops.processor — EXPOSES_RUNTIME_INSTANCE → logging.RootLogger (Instance found in module global namespace)
- holiday_ops.processor — IMPORTS → AccountCommands (Runtime module namespace reference)
- holiday_ops.processor — IMPORTS → BigWorld (Runtime module namespace reference)
- holiday_ops.processor — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- holiday_ops.processor — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- holiday_ops.processor — IMPORTS → gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- holiday_ops.processor — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.processor — IMPORTS → holiday_ops_common.ho_account_commands (Runtime module namespace reference)
- holiday_ops.processor — IMPORTS → holiday_ops_common.items.holiday_ops (Runtime module namespace reference)
- holiday_ops.processor — IMPORTS → logging (Runtime module namespace reference)
- holiday_ops.processor — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:24Z | runtime_introspection | Read-only REPL inventory: 271 symbols and 264 relationships.
