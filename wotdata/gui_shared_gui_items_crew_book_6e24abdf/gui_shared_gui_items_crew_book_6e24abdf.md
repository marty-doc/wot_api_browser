# gui.shared.gui_items.crew_book runtime API

- Module: gui.shared.gui_items.crew_book
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:04Z
- Symbols: 153
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.crew_book

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "CREW_BOOK_RARITY", 
    "CREW_BOOK_SPREAD", 
    "CrewBook", 
    "FittingItem", 
    "GUI_ITEM_TYPE", 
    "ILobbyContext", 
    "R", 
    "absolute_import", 
    "backport", 
    "cmp", 
    "dependency", 
    "nations", 
    "orderCmp", 
    "orderKey", 
    "parseIntCompactDescr", 
    "replaceHyphenToUnderscore", 
    "sortItems", 
    "stripExpAmountTags", 
    "tankmen"
  ]
}

### gui.shared.gui_items.crew_book.CREW_BOOK_RARITY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL_TYPES", 
    "CREW_COMMON", 
    "CREW_EPIC", 
    "CREW_RARE", 
    "NO_NATION_TYPES", 
    "ORDER", 
    "PERSONAL", 
    "UNIVERSAL", 
    "UNIVERSAL_BROCHURE", 
    "UNIVERSAL_GUIDE"
  ], 
  "bases": []
}

### gui.shared.gui_items.crew_book.CREW_BOOK_SPREAD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL_SPREADS", 
    "CREW_BOOK", 
    "CREW_BOOK_NO_NATION", 
    "PERSONAL_BOOK"
  ], 
  "bases": []
}

### gui.shared.gui_items.crew_book.CrewBook

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "_CrewBook__count", 
    "_CrewBook__id", 
    "_CrewBook__lobbyContext", 
    "_bookData", 
    "_crewBookTypesConfig", 
    "_crewBooksConfig", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_getShortInfoKey", 
    "formattedShortDescription", 
    "fullDescription", 
    "getBonusIconName", 
    "getBookSpread", 
    "getBookType", 
    "getBookTypeOrder", 
    "getFreeCount", 
    "getGUIEmblemID", 
    "getID", 
    "getName", 
    "getNation", 
    "getNationID", 
    "getShopIcon", 
    "getXP", 
    "hasNoNation", 
    "icon", 
    "inAccount", 
    "inventoryCount", 
    "isCommon", 
    "isForPurchase", 
    "isForSale", 
    "isPersonal", 
    "level", 
    "nationID", 
    "shortDescription", 
    "userName"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.shared.gui_items.crew_book.CrewBook._bookData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook._crewBookTypesConfig

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook._crewBooksConfig

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook._getShortInfoKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook.formattedShortDescription

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook.getBonusIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook.getBookSpread

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook.getBookType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook.getBookTypeOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook.getFreeCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook.getNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook.getNationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook.getXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook.hasNoNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook.inAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook.isCommon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook.isForPurchase

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook.isForSale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook.isPersonal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.CrewBook.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

### gui.shared.gui_items.crew_book.FittingItem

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

### gui.shared.gui_items.crew_book.FittingItem._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem._getAltPrice

- Kind: method
- Signature: (self, buyPrice, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem._getShortInfoKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem._isEnoughMoney

- Kind: method
- Signature: (cls, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.fullyConfigured

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.getBigHighlightType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.getBigOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.getBonusIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.getBuyPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.getConflictedEquipments

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.getHighlightType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.getParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.getSellPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.getShopIcon

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.getTarget

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.isBoughtForAltPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.isForSale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.isHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.isInInventory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.isInOtherLayout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.isInSetup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.isInitiallyUnlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.isRemovable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.isUnlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.mayObtainForMoney

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.mayObtainWithMoneyExchange

- Kind: method
- Signature: (self, money, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.mayPurchaseWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.mayRemove

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.rentInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.restoreInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.sellPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.FittingItem.userType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

### gui.shared.gui_items.crew_book.GUI_ITEM_TYPE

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

### gui.shared.gui_items.crew_book.ILobbyContext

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

### gui.shared.gui_items.crew_book.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

### gui.shared.gui_items.crew_book.cmp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.crew_book.orderCmp

- Kind: function
- Signature: (item1, item2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.crew_book.orderKey

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.crew_book.parseIntCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.crew_book.replaceHyphenToUnderscore

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.crew_book.sortItems

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.crew_book.stripExpAmountTags

- Kind: function
- Signature: (descr)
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

- gui.shared.gui_items.crew_book.CrewBook — DECLARES_METHOD → gui.shared.gui_items.crew_book.CrewBook._bookData (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_METHOD → gui.shared.gui_items.crew_book.CrewBook._crewBookTypesConfig (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_METHOD → gui.shared.gui_items.crew_book.CrewBook._crewBooksConfig (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_METHOD → gui.shared.gui_items.crew_book.CrewBook._getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_METHOD → gui.shared.gui_items.crew_book.CrewBook._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_METHOD → gui.shared.gui_items.crew_book.CrewBook._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_METHOD → gui.shared.gui_items.crew_book.CrewBook.formattedShortDescription (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_METHOD → gui.shared.gui_items.crew_book.CrewBook.getBonusIconName (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_METHOD → gui.shared.gui_items.crew_book.CrewBook.getBookSpread (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_METHOD → gui.shared.gui_items.crew_book.CrewBook.getBookType (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_METHOD → gui.shared.gui_items.crew_book.CrewBook.getBookTypeOrder (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_METHOD → gui.shared.gui_items.crew_book.CrewBook.getFreeCount (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_METHOD → gui.shared.gui_items.crew_book.CrewBook.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_METHOD → gui.shared.gui_items.crew_book.CrewBook.getID (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_METHOD → gui.shared.gui_items.crew_book.CrewBook.getName (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_METHOD → gui.shared.gui_items.crew_book.CrewBook.getNation (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_METHOD → gui.shared.gui_items.crew_book.CrewBook.getNationID (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_METHOD → gui.shared.gui_items.crew_book.CrewBook.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_METHOD → gui.shared.gui_items.crew_book.CrewBook.getXP (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_METHOD → gui.shared.gui_items.crew_book.CrewBook.hasNoNation (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_METHOD → gui.shared.gui_items.crew_book.CrewBook.inAccount (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_METHOD → gui.shared.gui_items.crew_book.CrewBook.isCommon (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_METHOD → gui.shared.gui_items.crew_book.CrewBook.isPersonal (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.CrewBook.fullDescription (Runtime property descriptor)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.CrewBook.icon (Runtime property descriptor)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.CrewBook.inventoryCount (Runtime property descriptor)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.CrewBook.isForPurchase (Runtime property descriptor)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.CrewBook.isForSale (Runtime property descriptor)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.CrewBook.level (Runtime property descriptor)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.CrewBook.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.crew_book.CrewBook — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.CrewBook.userName (Runtime property descriptor)
- gui.shared.gui_items.crew_book.CrewBook — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem._compare (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem._getAltPrice (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem._getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem._isEnoughMoney (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem._mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem._sortByType (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.getBigHighlightType (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.getBigOverlayType (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.getBuyPrice (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.getConflictedEquipments (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.getExtraIconInfo (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.getHighlightType (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.getMechanics (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.getOverlayType (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.getParams (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.getRentPackage (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.getSellPrice (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.getTarget (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.isPreviewAllowed (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.isRestoreAvailable (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.isRestorePossible (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.mayObtainForMoney (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.mayObtainWithMoneyExchange (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.mayPurchaseWithExchange (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.mayRemove (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.mayRent (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.mayRestore (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_book.FittingItem.mayRestoreWithExchange (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.buyPrices (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.descriptor (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.fullDescription (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.fullyConfigured (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.icon (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.iconSmall (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.inventoryCount (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.isBoughtForAltPrice (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.isCollectible (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.isForSale (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.isHidden (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.isInInventory (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.isInitiallyUnlocked (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.isPremium (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.isPremiumIGR (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.isRemovable (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.isRentPromotion (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.isRentable (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.isRented (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.isSecret (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.isUnlocked (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.level (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.longDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.longUserName (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.minRentPrice (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.name (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.rentInfo (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.rentLeftTime (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.restoreInfo (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.sellPrices (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.shortDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.shortUserName (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.userName (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.FittingItem.userType (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.crew_book.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.update (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.crew_book.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.gui_items.crew_book.ILobbyContext — DECLARES_PROPERTY → gui.shared.gui_items.crew_book.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.gui_items.crew_book.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.crew_book — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.crew_book — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.crew_book — IMPORTS → items.tankmen (Runtime module namespace reference)
- gui.shared.gui_items.crew_book — IMPORTS → nations (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:04Z | runtime_introspection | Read-only REPL inventory: 153 symbols and 147 relationships.
