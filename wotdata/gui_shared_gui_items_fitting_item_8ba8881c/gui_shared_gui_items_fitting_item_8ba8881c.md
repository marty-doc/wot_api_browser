# gui.shared.gui_items.fitting_item runtime API

- Module: gui.shared.gui_items.fitting_item
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:11Z
- Symbols: 220
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.fitting_item

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "BigWorld", 
    "Currency", 
    "FittingItem", 
    "GUIItem", 
    "GUI_ITEM_ECONOMY_CODE", 
    "GUI_ITEM_TYPE", 
    "GUI_SETTINGS", 
    "HasIntCD", 
    "ICONS_MASK", 
    "ISeasonsController", 
    "ITEM_PRICES_EMPTY", 
    "ITEM_PRICE_EMPTY", 
    "ItemHighlightTypes", 
    "ItemPrice", 
    "ItemPrices", 
    "LOG_CURRENT_EXCEPTION", 
    "MONEY_UNDEFINED", 
    "Money", 
    "RentalInfoProvider", 
    "SLOT_HIGHLIGHT_TO_ITEM_HIGHLIGHT_TYPES", 
    "SLOT_HIGHLIGHT_TYPES", 
    "SeasonRentDuration", 
    "SeasonRentInfo", 
    "TELECOM_RENTALS_RENT_KEY", 
    "_BIG_HIGHLIGHT_TYPES_MAP", 
    "_RentalInfoProvider", 
    "absolute_import", 
    "canBuyWithGoldExchange", 
    "chain", 
    "cmp", 
    "dependency", 
    "first", 
    "formatters", 
    "getShortDescr", 
    "getTypeInfoByName", 
    "i18n", 
    "iteritems", 
    "itervalues", 
    "namedtuple", 
    "params_helper", 
    "stripColorTagDescrTags", 
    "time_utils", 
    "typing", 
    "vehicles", 
    "viewitems"
  ]
}

### gui.shared.gui_items.fitting_item.Currency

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

### gui.shared.gui_items.fitting_item.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Currency"
}

### gui.shared.gui_items.fitting_item.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Currency"
}

### gui.shared.gui_items.fitting_item.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Currency"
}

### gui.shared.gui_items.fitting_item.FittingItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 97, 
  "attribute_names": [
    "TARGETS", 
    "_MECHANICS_FACTORY", 
    "_buyPrices", 
    "_compare", 
    "_descriptor", 
    "_fullyConfigured", 
    "_getAltPrice", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_getShortInfoKey", 
    "_inventoryCount", 
    "_isBoughtForAltPrice", 
    "_isEnoughMoney", 
    "_isHidden", 
    "_isInitiallyUnlocked", 
    "_isUnlocked", 
    "_mayConsumeWalletResources", 
    "_mayPurchase", 
    "_rentInfo", 
    "_restoreInfo", 
    "_sellPrices", 
    "_sortByType", 
    "buyPrices", 
    "descriptor", 
    "fullDescription", 
    "fullyConfigured", 
    "getBigHighlightType", 
    "getBigOverlayType", 
    "getBonusIcon", 
    "getBuyPrice", 
    "getConflictedEquipments", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getHighlightType", 
    "getInstalledVehicles", 
    "getMechanics", 
    "getOverlayType", 
    "getParams", 
    "getRentPackage", 
    "getSellPrice", 
    "getShopIcon", 
    "getShortInfo", 
    "getTarget", 
    "icon", 
    "iconSmall", 
    "inventoryCount", 
    "isBoughtForAltPrice", 
    "isCollectible", 
    "isForSale", 
    "isHidden", 
    "isInInventory", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInitiallyUnlocked", 
    "isInstalled", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isRemovable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isSecret", 
    "isUnlocked", 
    "level", 
    "longDescriptionSpecial", 
    "longUserName", 
    "mayInstall", 
    "mayObtainForMoney", 
    "mayObtainWithMoneyExchange", 
    "mayPurchase", 
    "mayPurchaseWithExchange", 
    "mayRemove", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentPrice", 
    "name", 
    "rentInfo", 
    "rentLeftTime", 
    "restoreInfo", 
    "sellPrices", 
    "shortDescription", 
    "shortDescriptionSpecial", 
    "shortUserName", 
    "userName", 
    "userType"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

### gui.shared.gui_items.fitting_item.FittingItem._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem._getAltPrice

- Kind: method
- Signature: (self, buyPrice, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem._getShortInfoKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem._isEnoughMoney

- Kind: method
- Signature: (cls, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.fullyConfigured

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.getBigHighlightType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.getBigOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.getBonusIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.getBuyPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.getConflictedEquipments

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.getHighlightType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.getParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.getSellPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.getShopIcon

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.getTarget

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.isBoughtForAltPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.isForSale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.isHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.isInInventory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.isInOtherLayout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.isInSetup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.isInitiallyUnlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.isRemovable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.isUnlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.mayObtainForMoney

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.mayObtainWithMoneyExchange

- Kind: method
- Signature: (self, money, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.mayPurchaseWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.mayRemove

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.rentInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.restoreInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.sellPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.FittingItem.userType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

### gui.shared.gui_items.fitting_item.GUIItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_compare", 
    "_intCD", 
    "_strCD", 
    "innationID", 
    "intCD", 
    "intCDO", 
    "itemTypeID", 
    "itemTypeName", 
    "itemsFactory", 
    "nationID", 
    "nationName", 
    "nationUserName", 
    "strCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.fitting_item.GUIItem._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.GUIItem"
}

### gui.shared.gui_items.fitting_item.GUIItem.innationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.GUIItem"
}

### gui.shared.gui_items.fitting_item.GUIItem.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.GUIItem"
}

### gui.shared.gui_items.fitting_item.GUIItem.intCDO

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.GUIItem"
}

### gui.shared.gui_items.fitting_item.GUIItem.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.fitting_item.GUIItem"
}

### gui.shared.gui_items.fitting_item.GUIItem.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.GUIItem"
}

### gui.shared.gui_items.fitting_item.GUIItem.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.GUIItem"
}

### gui.shared.gui_items.fitting_item.GUIItem.nationName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.GUIItem"
}

### gui.shared.gui_items.fitting_item.GUIItem.nationUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.GUIItem"
}

### gui.shared.gui_items.fitting_item.GUIItem.strCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.GUIItem"
}

### gui.shared.gui_items.fitting_item.GUI_ITEM_ECONOMY_CODE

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

### gui.shared.gui_items.fitting_item.GUI_ITEM_ECONOMY_CODE.getCurrencyError

- Kind: method
- Signature: (cls, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.GUI_ITEM_ECONOMY_CODE"
}

### gui.shared.gui_items.fitting_item.GUI_ITEM_ECONOMY_CODE.isCurrencyError

- Kind: method
- Signature: (cls, errCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.GUI_ITEM_ECONOMY_CODE"
}

### gui.shared.gui_items.fitting_item.GUI_ITEM_TYPE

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

### gui.shared.gui_items.fitting_item.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.shared.gui_items.fitting_item.HasIntCD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_HasIntCD__compare", 
    "_parseIntCompDescr", 
    "innationID", 
    "intCD", 
    "intCompactDescr", 
    "itemTypeID", 
    "itemTypeName", 
    "nationID", 
    "nationName", 
    "nationUserName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.fitting_item.HasIntCD._HasIntCD__compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.HasIntCD"
}

### gui.shared.gui_items.fitting_item.HasIntCD._parseIntCompDescr

- Kind: method
- Signature: (self, intCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.HasIntCD"
}

### gui.shared.gui_items.fitting_item.HasIntCD.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.HasIntCD"
}

### gui.shared.gui_items.fitting_item.HasIntCD.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.HasIntCD"
}

### gui.shared.gui_items.fitting_item.HasIntCD.nationName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.HasIntCD"
}

### gui.shared.gui_items.fitting_item.HasIntCD.nationUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.HasIntCD"
}

### gui.shared.gui_items.fitting_item.ICONS_MASK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.fitting_item.ISeasonsController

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

### gui.shared.gui_items.fitting_item.ISeasonsController.getCurrentCycleID

- Kind: method
- Signature: (self, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.ISeasonsController"
}

### gui.shared.gui_items.fitting_item.ISeasonsController.getCurrentSeason

- Kind: method
- Signature: (self, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.ISeasonsController"
}

### gui.shared.gui_items.fitting_item.ISeasonsController.getSeason

- Kind: method
- Signature: (self, seasonType, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.ISeasonsController"
}

### gui.shared.gui_items.fitting_item.ISeasonsController.hasAnySeason

- Kind: method
- Signature: (self, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.ISeasonsController"
}

### gui.shared.gui_items.fitting_item.ISeasonsController.isSeasonActive

- Kind: method
- Signature: (self, seasonID, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.ISeasonsController"
}

### gui.shared.gui_items.fitting_item.ISeasonsController.isSeasonCycleActive

- Kind: method
- Signature: (self, cycleID, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.ISeasonsController"
}

### gui.shared.gui_items.fitting_item.ISeasonsController.isWithinSeasonTime

- Kind: method
- Signature: (self, seasonID, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.ISeasonsController"
}

### gui.shared.gui_items.fitting_item.ItemHighlightTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_REPLACE", 
    "BUILT_IN_EQUIPMENT", 
    "EMPTY", 
    "EQUIPMENT_PLUS", 
    "INCOMPATIBLE_EQUIPMENT", 
    "MODERNIZED", 
    "MODERNIZED1", 
    "MODERNIZED2", 
    "MODERNIZED3", 
    "OPTIONAL_DEVICE", 
    "POST_PROGRESSION_MODIFICATION", 
    "PROGRESSION_STYLE_UPGRADED", 
    "TROPHY", 
    "TROPHY_BASIC", 
    "TROPHY_UPGRADED", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.shared.gui_items.fitting_item.ItemHighlightTypes._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.ItemHighlightTypes"
}

### gui.shared.gui_items.fitting_item.ItemPrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_ItemPrice__defPrice", 
    "_ItemPrice__price", 
    "defPrice", 
    "getActionPrc", 
    "getActionPrcAsMoney", 
    "getCurrency", 
    "isActionPrice", 
    "isDefined", 
    "price"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.fitting_item.ItemPrice.defPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrice"
}

### gui.shared.gui_items.fitting_item.ItemPrice.getActionPrc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrice"
}

### gui.shared.gui_items.fitting_item.ItemPrice.getActionPrcAsMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrice"
}

### gui.shared.gui_items.fitting_item.ItemPrice.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrice"
}

### gui.shared.gui_items.fitting_item.ItemPrice.isActionPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrice"
}

### gui.shared.gui_items.fitting_item.ItemPrice.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrice"
}

### gui.shared.gui_items.fitting_item.ItemPrice.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrice"
}

### gui.shared.gui_items.fitting_item.ItemPrices

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ItemPrices__itemAltPrice", 
    "_ItemPrices__itemPrice", 
    "_priceValueGenerator", 
    "getMaxValuesAsMoney", 
    "getMinItemPriceByCurrency", 
    "getSum", 
    "hasAltPrice", 
    "hasPriceIn", 
    "itemAltPrice", 
    "itemPrice", 
    "iteritems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.fitting_item.ItemPrices._priceValueGenerator

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrices"
}

### gui.shared.gui_items.fitting_item.ItemPrices.getMaxValuesAsMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrices"
}

### gui.shared.gui_items.fitting_item.ItemPrices.getMinItemPriceByCurrency

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrices"
}

### gui.shared.gui_items.fitting_item.ItemPrices.getSum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrices"
}

### gui.shared.gui_items.fitting_item.ItemPrices.hasAltPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrices"
}

### gui.shared.gui_items.fitting_item.ItemPrices.hasPriceIn

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrices"
}

### gui.shared.gui_items.fitting_item.ItemPrices.itemAltPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrices"
}

### gui.shared.gui_items.fitting_item.ItemPrices.itemPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrices"
}

### gui.shared.gui_items.fitting_item.ItemPrices.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrices"
}

### gui.shared.gui_items.fitting_item.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.fitting_item.Money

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

### gui.shared.gui_items.fitting_item.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

### gui.shared.gui_items.fitting_item.RentalInfoProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_getLastFutureCycleRentInfo", 
    "_getSeasonExpiryTime", 
    "canRentRenewForSeason", 
    "getActiveSeasonRent", 
    "getExpiryState", 
    "getLastCycleRentInfo", 
    "getRentalPeriodInCycles", 
    "getTimeLeft", 
    "seasonsController"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.RentalInfoProvider"
  ]
}

### gui.shared.gui_items.fitting_item.RentalInfoProvider._getLastFutureCycleRentInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.RentalInfoProvider"
}

### gui.shared.gui_items.fitting_item.RentalInfoProvider._getSeasonExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.RentalInfoProvider"
}

### gui.shared.gui_items.fitting_item.RentalInfoProvider.canRentRenewForSeason

- Kind: method
- Signature: (self, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.RentalInfoProvider"
}

### gui.shared.gui_items.fitting_item.RentalInfoProvider.getActiveSeasonRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.RentalInfoProvider"
}

### gui.shared.gui_items.fitting_item.RentalInfoProvider.getExpiryState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.RentalInfoProvider"
}

### gui.shared.gui_items.fitting_item.RentalInfoProvider.getLastCycleRentInfo

- Kind: method
- Signature: (self, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.RentalInfoProvider"
}

### gui.shared.gui_items.fitting_item.RentalInfoProvider.getRentalPeriodInCycles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.RentalInfoProvider"
}

### gui.shared.gui_items.fitting_item.RentalInfoProvider.getTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.RentalInfoProvider"
}

### gui.shared.gui_items.fitting_item.SLOT_HIGHLIGHT_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_BIG", 
    "BATTLE_BOOSTER_CREW_REPLACE", 
    "BATTLE_BOOSTER_CREW_REPLACE_BIG", 
    "BATTLE_BOOSTER_NAME", 
    "BUILT_IN_EQUIPMENT", 
    "BUILT_IN_EQUIPMENT_BIG", 
    "EQUIPMENT_MODERNIZED", 
    "EQUIPMENT_MODERNIZED_BIG", 
    "EQUIPMENT_PLUS", 
    "EQUIPMENT_PLUS_BIG", 
    "EQUIPMENT_TROPHY", 
    "EQUIPMENT_TROPHY_BASIC", 
    "EQUIPMENT_TROPHY_BASIC_BIG", 
    "EQUIPMENT_TROPHY_BIG", 
    "EQUIPMENT_TROPHY_UPGRADED", 
    "EQUIPMENT_TROPHY_UPGRADED_BIG", 
    "NO_HIGHLIGHT", 
    "OPTIONAL_DEVICE_NAME", 
    "TOOLTIP_BIG_HIGHLIGHT_PADDING_LEFT", 
    "TOOLTIP_BIG_HIGHLIGHT_PADDING_TOP", 
    "TOOLTIP_BIG_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_BIG_OVERLAY_PADDING_TOP", 
    "TOOLTIP_BUILD_IN_180_X_135_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_BUILD_IN_180_X_135_OVERLAY_PADDING_TOP", 
    "TOOLTIP_HIGHLIGHT_PADDING_LEFT", 
    "TOOLTIP_HIGHLIGHT_PADDING_TOP", 
    "TOOLTIP_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_OVERLAY_PADDING_TOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.fitting_item.SeasonRentDuration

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

### gui.shared.gui_items.fitting_item.SeasonRentInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SeasonRentInfo(seasonType, seasonID, duration, expiryTime)

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "duration", 
    "expiryTime", 
    "seasonID", 
    "seasonType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.gui_items.fitting_item.SeasonRentInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.SeasonRentInfo"
}

### gui.shared.gui_items.fitting_item.SeasonRentInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SeasonRentInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.SeasonRentInfo"
}

### gui.shared.gui_items.fitting_item.SeasonRentInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SeasonRentInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item.SeasonRentInfo"
}

### gui.shared.gui_items.fitting_item.SeasonRentInfo.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.SeasonRentInfo"
}

### gui.shared.gui_items.fitting_item.SeasonRentInfo.expiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.SeasonRentInfo"
}

### gui.shared.gui_items.fitting_item.SeasonRentInfo.seasonID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.SeasonRentInfo"
}

### gui.shared.gui_items.fitting_item.SeasonRentInfo.seasonType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.SeasonRentInfo"
}

### gui.shared.gui_items.fitting_item.TELECOM_RENTALS_RENT_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.fitting_item._RentalInfoProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

RentalInfoProvider(rentExpiryTime, compensations, battlesLeft, winsLeft, seasonRent, isRented, isTelecomRent, anyExpires, isExternalRent)

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "anyExpires", 
    "battlesLeft", 
    "compensations", 
    "isExternalRent", 
    "isRented", 
    "isTelecomRent", 
    "rentExpiryTime", 
    "seasonRent", 
    "winsLeft"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.gui_items.fitting_item._RentalInfoProvider._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item._RentalInfoProvider"
}

### gui.shared.gui_items.fitting_item._RentalInfoProvider._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new RentalInfoProvider object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item._RentalInfoProvider"
}

### gui.shared.gui_items.fitting_item._RentalInfoProvider._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new RentalInfoProvider object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.fitting_item._RentalInfoProvider"
}

### gui.shared.gui_items.fitting_item._RentalInfoProvider.anyExpires

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item._RentalInfoProvider"
}

### gui.shared.gui_items.fitting_item._RentalInfoProvider.battlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item._RentalInfoProvider"
}

### gui.shared.gui_items.fitting_item._RentalInfoProvider.compensations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item._RentalInfoProvider"
}

### gui.shared.gui_items.fitting_item._RentalInfoProvider.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item._RentalInfoProvider"
}

### gui.shared.gui_items.fitting_item._RentalInfoProvider.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item._RentalInfoProvider"
}

### gui.shared.gui_items.fitting_item._RentalInfoProvider.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item._RentalInfoProvider"
}

### gui.shared.gui_items.fitting_item._RentalInfoProvider.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item._RentalInfoProvider"
}

### gui.shared.gui_items.fitting_item._RentalInfoProvider.seasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item._RentalInfoProvider"
}

### gui.shared.gui_items.fitting_item._RentalInfoProvider.winsLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item._RentalInfoProvider"
}

### gui.shared.gui_items.fitting_item.canBuyWithGoldExchange

- Kind: function
- Signature: (price, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.fitting_item.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.fitting_item.cmp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.fitting_item.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.fitting_item.getShortDescr

- Kind: function
- Signature: (descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.fitting_item.getTypeInfoByName

- Kind: function
- Signature: (typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.fitting_item.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.fitting_item.itervalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.fitting_item.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.fitting_item.stripColorTagDescrTags

- Kind: function
- Signature: (descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.fitting_item.viewitems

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

- gui.shared.gui_items.fitting_item.Currency — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Currency.convertExternal (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Currency — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Currency — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem._compare (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem._getAltPrice (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem._getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem._isEnoughMoney (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem._mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem._sortByType (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.getBigHighlightType (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.getBigOverlayType (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.getBuyPrice (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.getConflictedEquipments (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.getExtraIconInfo (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.getHighlightType (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.getMechanics (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.getOverlayType (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.getParams (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.getRentPackage (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.getSellPrice (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.getTarget (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.isPreviewAllowed (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.isRestoreAvailable (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.isRestorePossible (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.mayObtainForMoney (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.mayObtainWithMoneyExchange (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.mayPurchaseWithExchange (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.mayRemove (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.mayRent (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.mayRestore (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.FittingItem.mayRestoreWithExchange (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.buyPrices (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.descriptor (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.fullDescription (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.fullyConfigured (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.icon (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.iconSmall (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.inventoryCount (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.isBoughtForAltPrice (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.isCollectible (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.isForSale (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.isHidden (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.isInInventory (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.isInitiallyUnlocked (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.isPremium (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.isPremiumIGR (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.isRemovable (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.isRentPromotion (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.isRentable (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.isRented (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.isSecret (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.isUnlocked (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.level (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.longDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.longUserName (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.minRentPrice (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.name (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.rentInfo (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.rentLeftTime (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.restoreInfo (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.sellPrices (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.shortDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.shortUserName (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.userName (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.FittingItem.userType (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.GUIItem — DECLARES_METHOD → gui.shared.gui_items.fitting_item.GUIItem._compare (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.GUIItem.innationID (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.GUIItem.intCD (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.GUIItem.intCDO (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.GUIItem.itemTypeID (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.GUIItem.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.GUIItem.nationID (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.GUIItem.nationName (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.GUIItem.nationUserName (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.GUIItem.strCD (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.GUIItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.GUI_ITEM_ECONOMY_CODE — DECLARES_METHOD → gui.shared.gui_items.fitting_item.GUI_ITEM_ECONOMY_CODE.getCurrencyError (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.GUI_ITEM_ECONOMY_CODE — DECLARES_METHOD → gui.shared.gui_items.fitting_item.GUI_ITEM_ECONOMY_CODE.isCurrencyError (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.GUI_ITEM_ECONOMY_CODE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.HasIntCD — DECLARES_METHOD → gui.shared.gui_items.fitting_item.HasIntCD._HasIntCD__compare (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.HasIntCD — DECLARES_METHOD → gui.shared.gui_items.fitting_item.HasIntCD._parseIntCompDescr (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.HasIntCD — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.HasIntCD.intCD (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.HasIntCD — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.HasIntCD.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.HasIntCD — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.HasIntCD.nationName (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.HasIntCD — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.HasIntCD.nationUserName (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.HasIntCD — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.ISeasonsController — DECLARES_METHOD → gui.shared.gui_items.fitting_item.ISeasonsController.getCurrentCycleID (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ISeasonsController — DECLARES_METHOD → gui.shared.gui_items.fitting_item.ISeasonsController.getCurrentSeason (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ISeasonsController — DECLARES_METHOD → gui.shared.gui_items.fitting_item.ISeasonsController.getSeason (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ISeasonsController — DECLARES_METHOD → gui.shared.gui_items.fitting_item.ISeasonsController.hasAnySeason (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ISeasonsController — DECLARES_METHOD → gui.shared.gui_items.fitting_item.ISeasonsController.isSeasonActive (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ISeasonsController — DECLARES_METHOD → gui.shared.gui_items.fitting_item.ISeasonsController.isSeasonCycleActive (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ISeasonsController — DECLARES_METHOD → gui.shared.gui_items.fitting_item.ISeasonsController.isWithinSeasonTime (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ISeasonsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.ItemHighlightTypes — DECLARES_METHOD → gui.shared.gui_items.fitting_item.ItemHighlightTypes._initialize (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ItemHighlightTypes — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.ItemPrices — DECLARES_METHOD → gui.shared.gui_items.fitting_item.ItemPrices._priceValueGenerator (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ItemPrices — DECLARES_METHOD → gui.shared.gui_items.fitting_item.ItemPrices.getMaxValuesAsMoney (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ItemPrices — DECLARES_METHOD → gui.shared.gui_items.fitting_item.ItemPrices.getMinItemPriceByCurrency (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ItemPrices — DECLARES_METHOD → gui.shared.gui_items.fitting_item.ItemPrices.getSum (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ItemPrices — DECLARES_METHOD → gui.shared.gui_items.fitting_item.ItemPrices.hasAltPrice (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ItemPrices — DECLARES_METHOD → gui.shared.gui_items.fitting_item.ItemPrices.hasPriceIn (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ItemPrices — DECLARES_METHOD → gui.shared.gui_items.fitting_item.ItemPrices.iteritems (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ItemPrices — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.ItemPrices.itemAltPrice (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.ItemPrices — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.ItemPrices.itemPrice (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.ItemPrices — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.ItemPrice — DECLARES_METHOD → gui.shared.gui_items.fitting_item.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ItemPrice — DECLARES_METHOD → gui.shared.gui_items.fitting_item.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ItemPrice — DECLARES_METHOD → gui.shared.gui_items.fitting_item.ItemPrice.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ItemPrice — DECLARES_METHOD → gui.shared.gui_items.fitting_item.ItemPrice.isActionPrice (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ItemPrice — DECLARES_METHOD → gui.shared.gui_items.fitting_item.ItemPrice.isDefined (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ItemPrice — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.ItemPrice.defPrice (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.ItemPrice — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.ItemPrice.price (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.ItemPrice — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money._Money__convert (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money._copy (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money._setValue (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.apply (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.copy (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.exchange (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.get (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.getNegative (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.getPositive (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.getShortage (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.getSignValue (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.hasMoney (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.isCompound (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.isDefined (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.isSet (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.items (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.iterallitems (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.iteritems (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.makeFrom (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.makeMoney (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.replace (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.replaceAll (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.toAbs (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.toDict (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.toDictsList (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.toNonNegative (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_METHOD → gui.shared.gui_items.fitting_item.Money.toSignDict (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.Money.bpcoin (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.Money — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.Money.credits (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.Money — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.Money.crystal (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.Money — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.Money.currencies (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.Money — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.Money.equipCoin (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.Money — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.Money.eventCoin (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.Money — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.Money.gold (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.RentalInfoProvider — DECLARES_METHOD → gui.shared.gui_items.fitting_item.RentalInfoProvider._getLastFutureCycleRentInfo (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.RentalInfoProvider — DECLARES_METHOD → gui.shared.gui_items.fitting_item.RentalInfoProvider._getSeasonExpiryTime (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.RentalInfoProvider — DECLARES_METHOD → gui.shared.gui_items.fitting_item.RentalInfoProvider.canRentRenewForSeason (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.RentalInfoProvider — DECLARES_METHOD → gui.shared.gui_items.fitting_item.RentalInfoProvider.getActiveSeasonRent (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.RentalInfoProvider — DECLARES_METHOD → gui.shared.gui_items.fitting_item.RentalInfoProvider.getExpiryState (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.RentalInfoProvider — DECLARES_METHOD → gui.shared.gui_items.fitting_item.RentalInfoProvider.getLastCycleRentInfo (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.RentalInfoProvider — DECLARES_METHOD → gui.shared.gui_items.fitting_item.RentalInfoProvider.getRentalPeriodInCycles (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.RentalInfoProvider — DECLARES_METHOD → gui.shared.gui_items.fitting_item.RentalInfoProvider.getTimeLeft (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.RentalInfoProvider — INHERITS → gui.shared.gui_items.fitting_item.RentalInfoProvider (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.SLOT_HIGHLIGHT_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.SeasonRentDuration — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.SeasonRentInfo — DECLARES_METHOD → gui.shared.gui_items.fitting_item.SeasonRentInfo._asdict (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.SeasonRentInfo — DECLARES_METHOD → gui.shared.gui_items.fitting_item.SeasonRentInfo._make (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.SeasonRentInfo — DECLARES_METHOD → gui.shared.gui_items.fitting_item.SeasonRentInfo._replace (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.SeasonRentInfo — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.SeasonRentInfo.duration (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.SeasonRentInfo — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.SeasonRentInfo.expiryTime (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.SeasonRentInfo — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.SeasonRentInfo.seasonID (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.SeasonRentInfo — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item.SeasonRentInfo.seasonType (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.SeasonRentInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.fitting_item._RentalInfoProvider — DECLARES_METHOD → gui.shared.gui_items.fitting_item._RentalInfoProvider._asdict (Runtime class dictionary)
- gui.shared.gui_items.fitting_item._RentalInfoProvider — DECLARES_METHOD → gui.shared.gui_items.fitting_item._RentalInfoProvider._make (Runtime class dictionary)
- gui.shared.gui_items.fitting_item._RentalInfoProvider — DECLARES_METHOD → gui.shared.gui_items.fitting_item._RentalInfoProvider._replace (Runtime class dictionary)
- gui.shared.gui_items.fitting_item._RentalInfoProvider — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item._RentalInfoProvider.anyExpires (Runtime property descriptor)
- gui.shared.gui_items.fitting_item._RentalInfoProvider — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item._RentalInfoProvider.battlesLeft (Runtime property descriptor)
- gui.shared.gui_items.fitting_item._RentalInfoProvider — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item._RentalInfoProvider.compensations (Runtime property descriptor)
- gui.shared.gui_items.fitting_item._RentalInfoProvider — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item._RentalInfoProvider.isExternalRent (Runtime property descriptor)
- gui.shared.gui_items.fitting_item._RentalInfoProvider — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item._RentalInfoProvider.isRented (Runtime property descriptor)
- gui.shared.gui_items.fitting_item._RentalInfoProvider — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item._RentalInfoProvider.isTelecomRent (Runtime property descriptor)
- gui.shared.gui_items.fitting_item._RentalInfoProvider — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item._RentalInfoProvider.rentExpiryTime (Runtime property descriptor)
- gui.shared.gui_items.fitting_item._RentalInfoProvider — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item._RentalInfoProvider.seasonRent (Runtime property descriptor)
- gui.shared.gui_items.fitting_item._RentalInfoProvider — DECLARES_PROPERTY → gui.shared.gui_items.fitting_item._RentalInfoProvider.winsLeft (Runtime property descriptor)
- gui.shared.gui_items.fitting_item._RentalInfoProvider — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.fitting_item — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.shared.gui_items.fitting_item — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.gui_items.fitting_item — IMPORTS → gui.shared.items_parameters.formatters (Runtime module namespace reference)
- gui.shared.gui_items.fitting_item — IMPORTS → gui.shared.items_parameters.params_helper (Runtime module namespace reference)
- gui.shared.gui_items.fitting_item — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.fitting_item — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.shared.gui_items.fitting_item — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.shared.gui_items.fitting_item — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.shared.gui_items.fitting_item — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:11Z | runtime_introspection | Read-only REPL inventory: 220 symbols and 214 relationships.
