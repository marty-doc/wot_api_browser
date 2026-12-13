# gui.shared.formatters runtime API

- Module: gui.shared.formatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:01Z
- Symbols: 188
- Resources: 0

## Runtime symbols

### gui.shared.formatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 69, 
  "attribute_names": [
    "ActualPrice", 
    "CURRENCIES_CONSTANTS", 
    "Currency", 
    "GUI_ITEM_ECONOMY_CODE", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IItemsCache", 
    "Money", 
    "Optional", 
    "R", 
    "TOOLTIPS", 
    "_checkPriceIsAllowed", 
    "_getFormattedPrice", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "calculateWinRate", 
    "chooseItemPriceVO", 
    "combinations", 
    "currency", 
    "date_time", 
    "decimal_round", 
    "dependency", 
    "division", 
    "formatActionPrices", 
    "formatGoldPrice", 
    "formatPrice", 
    "formatPriceForCurrency", 
    "formatPriceValue", 
    "formatPurchaseItems", 
    "getBWFormatter", 
    "getGlobalRatingFmt", 
    "getItemPricesVO", 
    "getItemPricesVOWithReason", 
    "getItemRestorePricesVO", 
    "getItemSellPricesVO", 
    "getItemUnlockPricesVO", 
    "getMoneyVO", 
    "getMoneyVOWithReason", 
    "getRoleIcon", 
    "getRoleText", 
    "getRoleTextWithIcon", 
    "getRoleTextWithLabel", 
    "getStyle", 
    "getUnlockDiscountXpVO", 
    "i18n", 
    "icons", 
    "int2roman", 
    "logging", 
    "makeHtmlString", 
    "makeString", 
    "moneyWithIcon", 
    "numbers", 
    "plain_text", 
    "ranges", 
    "servers", 
    "tankmen", 
    "text_styles", 
    "time_formatters", 
    "updateActionInViewModel", 
    "vehicle_filters"
  ]
}

### gui.shared.formatters.ActualPrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BUY_PRICE", 
    "RENT_PRICE", 
    "RESTORE_PRICE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.formatters.CURRENCIES_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "BPBIT", 
    "BPCOIN", 
    "BPCOIN_COLOR", 
    "BPCOIN_INDEX", 
    "BRCOIN", 
    "CREDITS", 
    "CREDITS_COLOR", 
    "CREDITS_INDEX", 
    "CRYSTAL", 
    "CRYSTAL_COLOR", 
    "CRYSTAL_INDEX", 
    "EQUIP_COIN", 
    "EQUIP_COIN_COLOR", 
    "EQUIP_COIN_INDEX", 
    "ERROR", 
    "EVENT_COIN", 
    "EVENT_COIN_COLOR", 
    "EVENT_COIN_INDEX", 
    "FREE_XP", 
    "GOLD", 
    "GOLD_BIG_COLOR", 
    "GOLD_COLOR", 
    "GOLD_INDEX", 
    "SINGAPORE_ALTERNATIVE_CURRENCIES_SET", 
    "WDR_COIN", 
    "WDR_COIN_COLOR", 
    "XP_COST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.formatters.Currency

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

### gui.shared.formatters.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Currency"
}

### gui.shared.formatters.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Currency"
}

### gui.shared.formatters.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Currency"
}

### gui.shared.formatters.GUI_ITEM_ECONOMY_CODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "CENTER_UNAVAILABLE", 
    "ITEM_IS_DUPLICATED", 
    "ITEM_IS_HIDDEN", 
    "ITEM_NO_PRICE", 
    "NOT_ENOUGH_BPCOIN", 
    "NOT_ENOUGH_CREDITS", 
    "NOT_ENOUGH_CRYSTAL", 
    "NOT_ENOUGH_CURRENCIES", 
    "NOT_ENOUGH_EQUIP_COIN", 
    "NOT_ENOUGH_EVENT_COIN", 
    "NOT_ENOUGH_GOLD", 
    "NOT_ENOUGH_MONEY", 
    "NO_RENT_PRICE", 
    "RENTAL_DISABLED", 
    "RENTAL_TIME_EXCEEDED", 
    "RESTORE_DISABLED", 
    "UNDEFINED", 
    "UNLOCK_ERROR", 
    "WALLET_NOT_AVAILABLE", 
    "getCurrencyError", 
    "isCurrencyError"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.formatters.GUI_ITEM_ECONOMY_CODE.getCurrencyError

- Kind: method
- Signature: (cls, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.GUI_ITEM_ECONOMY_CODE"
}

### gui.shared.formatters.GUI_ITEM_ECONOMY_CODE.isCurrencyError

- Kind: method
- Signature: (cls, errCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.GUI_ITEM_ECONOMY_CODE"
}

### gui.shared.formatters.GUI_ITEM_TYPE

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

### gui.shared.formatters.ICustomizationService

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

### gui.shared.formatters.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

### gui.shared.formatters.IItemsCache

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

### gui.shared.formatters.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.IItemsCache"
}

### gui.shared.formatters.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.IItemsCache"
}

### gui.shared.formatters.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.IItemsCache"
}

### gui.shared.formatters.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.IItemsCache"
}

### gui.shared.formatters.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.IItemsCache"
}

### gui.shared.formatters.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.IItemsCache"
}

### gui.shared.formatters.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.IItemsCache"
}

### gui.shared.formatters.Money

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

### gui.shared.formatters.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.Money"
}

### gui.shared.formatters.TOOLTIPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "

### gui.shared.formatters.TOOLTIPS.battleresults_efficiencyheader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.contact_status_inbattle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.crewRole

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.customizationDisabledItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.customizationItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.elen_excel_addparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.elen_excel_addparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.elen_excel_objparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.elen_excel_objparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.elen_summary_battles_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.elen_summary_param_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.elen_summary_param_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.elen_summary_rank

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.elen_summary_table_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.elen_summary_table_all_header

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.elen_task_eventtype_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.elen_task_eventtype_notfull

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.elen_task_selection

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.getAdvancedDescription

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.getAdvancedHeaderShellType

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.getAvgParameterCommentKey

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.getAwardBody

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.getAwardHeader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.getHeaderBtnClickDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.getHeaderBtnDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.getHeaderBtnTitle

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.getItemBoxTooltip

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.getNotRecruitedTankmanEventName

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.getRentLeftTypeLabel

- Kind: method
- Signature: (cls, rentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.roleForSkill

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.tank_params_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.template_all_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.vehicleparams_bonus_extra

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters.TOOLTIPS.vehiclepreview_buybutton_all

- Kind: method
- Signature: (cls, key0, part)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

### gui.shared.formatters._checkPriceIsAllowed

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters._getFormattedPrice

- Kind: function
- Signature: (price, isBuying, checkGold)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters._logger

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

### gui.shared.formatters.calculateWinRate

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.chooseItemPriceVO

- Kind: function
- Signature: (priceType, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.combinations

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

combinations(iterable, r) --> combinations object

Return successive r-length combinations of elements in the iterable.

combinations(range(4), 3) --> (0,1,2), (0,1,3), (0,2,3), (1,2,3)

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.formatters.decimal_round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.formatActionPrices

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.formatGoldPrice

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.formatPrice

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.formatPriceForCurrency

- Kind: function
- Signature: (money, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.formatPriceValue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.formatPurchaseItems

- Kind: function
- Signature: (purchaseItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.getBWFormatter

- Kind: function
- Signature: (currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.getGlobalRatingFmt

- Kind: function
- Signature: (globalRating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.getItemPricesVO

- Kind: function
- Signature: (*itemPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.getItemPricesVOWithReason

- Kind: function
- Signature: (reason, *itemPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.getItemRestorePricesVO

- Kind: function
- Signature: (*prices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.getItemSellPricesVO

- Kind: function
- Signature: (sellCurrency, *sellPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.getItemUnlockPricesVO

- Kind: function
- Signature: (*unlockProps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.getMoneyVO

- Kind: function
- Signature: (moneyObj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.getMoneyVOWithReason

- Kind: function
- Signature: (errorMsg, moneyObj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.getRoleIcon

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.getRoleText

- Kind: function
- Signature: (roleLabel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.getRoleTextWithIcon

- Kind: function
- Signature: (role, roleLabel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.getRoleTextWithLabel

- Kind: function
- Signature: (role, roleLabel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.getStyle

- Kind: function
- Signature: (currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.getUnlockDiscountXpVO

- Kind: function
- Signature: (unlockProps, xpType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.makeString

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.moneyWithIcon

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.updateActionInViewModel

- Kind: function
- Signature: (currency, actionPriceModel, itemPrice)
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

- gui.shared.formatters.ActualPrice — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.CURRENCIES_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.Currency — DECLARES_METHOD → gui.shared.formatters.Currency.convertExternal (Runtime class dictionary)
- gui.shared.formatters.Currency — DECLARES_METHOD → gui.shared.formatters.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.formatters.Currency — DECLARES_METHOD → gui.shared.formatters.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.formatters.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.formatters.GUI_ITEM_ECONOMY_CODE — DECLARES_METHOD → gui.shared.formatters.GUI_ITEM_ECONOMY_CODE.getCurrencyError (Runtime class dictionary)
- gui.shared.formatters.GUI_ITEM_ECONOMY_CODE — DECLARES_METHOD → gui.shared.formatters.GUI_ITEM_ECONOMY_CODE.isCurrencyError (Runtime class dictionary)
- gui.shared.formatters.GUI_ITEM_ECONOMY_CODE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.formatters.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.buyItems (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.createCtx (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.fini (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.getCtx (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.getItems (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.getPaints (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.getStyles (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.init (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.sellItem (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_METHOD → gui.shared.formatters.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService — DECLARES_PROPERTY → gui.shared.formatters.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.shared.formatters.ICustomizationService — DECLARES_PROPERTY → gui.shared.formatters.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.shared.formatters.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.IItemsCache — DECLARES_METHOD → gui.shared.formatters.IItemsCache.fini (Runtime class dictionary)
- gui.shared.formatters.IItemsCache — DECLARES_METHOD → gui.shared.formatters.IItemsCache.init (Runtime class dictionary)
- gui.shared.formatters.IItemsCache — DECLARES_METHOD → gui.shared.formatters.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.formatters.IItemsCache — DECLARES_METHOD → gui.shared.formatters.IItemsCache.update (Runtime class dictionary)
- gui.shared.formatters.IItemsCache — DECLARES_PROPERTY → gui.shared.formatters.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.formatters.IItemsCache — DECLARES_PROPERTY → gui.shared.formatters.IItemsCache.items (Runtime property descriptor)
- gui.shared.formatters.IItemsCache — DECLARES_PROPERTY → gui.shared.formatters.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.formatters.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money._Money__convert (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money._copy (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money._setValue (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.apply (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.copy (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.exchange (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.get (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.getCurrency (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.getNegative (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.getPositive (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.getShortage (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.getSignValue (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.hasMoney (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.isCompound (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.isDefined (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.isSet (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.items (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.iterallitems (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.iteritems (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.makeFrom (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.makeMoney (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.replace (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.replaceAll (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.toAbs (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.toDict (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.toDictsList (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.toNonNegative (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_METHOD → gui.shared.formatters.Money.toSignDict (Runtime class dictionary)
- gui.shared.formatters.Money — DECLARES_PROPERTY → gui.shared.formatters.Money.bpcoin (Runtime property descriptor)
- gui.shared.formatters.Money — DECLARES_PROPERTY → gui.shared.formatters.Money.credits (Runtime property descriptor)
- gui.shared.formatters.Money — DECLARES_PROPERTY → gui.shared.formatters.Money.crystal (Runtime property descriptor)
- gui.shared.formatters.Money — DECLARES_PROPERTY → gui.shared.formatters.Money.currencies (Runtime property descriptor)
- gui.shared.formatters.Money — DECLARES_PROPERTY → gui.shared.formatters.Money.equipCoin (Runtime property descriptor)
- gui.shared.formatters.Money — DECLARES_PROPERTY → gui.shared.formatters.Money.eventCoin (Runtime property descriptor)
- gui.shared.formatters.Money — DECLARES_PROPERTY → gui.shared.formatters.Money.gold (Runtime property descriptor)
- gui.shared.formatters.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.level (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — DECLARES_METHOD → gui.shared.formatters.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.combinations — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.formatters — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.formatters — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.formatters — IMPORTS → gui.shared.formatters.currency (Runtime module namespace reference)
- gui.shared.formatters — IMPORTS → gui.shared.formatters.date_time (Runtime module namespace reference)
- gui.shared.formatters — IMPORTS → gui.shared.formatters.icons (Runtime module namespace reference)
- gui.shared.formatters — IMPORTS → gui.shared.formatters.numbers (Runtime module namespace reference)
- gui.shared.formatters — IMPORTS → gui.shared.formatters.plain_text (Runtime module namespace reference)
- gui.shared.formatters — IMPORTS → gui.shared.formatters.ranges (Runtime module namespace reference)
- gui.shared.formatters — IMPORTS → gui.shared.formatters.servers (Runtime module namespace reference)
- gui.shared.formatters — IMPORTS → gui.shared.formatters.tankmen (Runtime module namespace reference)
- gui.shared.formatters — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.shared.formatters — IMPORTS → gui.shared.formatters.time_formatters (Runtime module namespace reference)
- gui.shared.formatters — IMPORTS → gui.shared.formatters.vehicle_filters (Runtime module namespace reference)
- gui.shared.formatters — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.formatters — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.shared.formatters — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:01Z | runtime_introspection | Read-only REPL inventory: 188 symbols and 171 relationships.
