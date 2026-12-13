# gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover runtime API

- Module: gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:46Z
- Symbols: 80
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "GameSeasonType", 
    "IItemsCache", 
    "ItemPrice", 
    "Money", 
    "R", 
    "RentType", 
    "RentalTermSelectionPopover", 
    "RentalTermSelectionPopoverMeta", 
    "STORE", 
    "SeasonRentDuration", 
    "ShopEvent", 
    "SoftException", 
    "_NOT_RENT_IDX", 
    "_SEASON_RENT_TERMS", 
    "absolute_import", 
    "backport", 
    "constants", 
    "dependency", 
    "getItemPricesVO", 
    "getMoneyVO", 
    "i18n", 
    "isWithinMaxRentTime", 
    "parseRentID", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.GameSeasonType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMP7", 
    "EPIC", 
    "EVENT_BATTLES", 
    "GRINCH", 
    "MAPBOX", 
    "NONE", 
    "RANKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice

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

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice.defPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice.getActionPrc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice.getActionPrcAsMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice.isActionPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money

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

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentType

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

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_RentalTermSelectionPopover__getInitialVO", 
    "_RentalTermSelectionPopover__onItemCacheSyncCompleted", 
    "_populate", 
    "itemsCache", 
    "selectTerm"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.RentalTermSelectionPopoverMeta.RentalTermSelectionPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover._RentalTermSelectionPopover__getInitialVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover._RentalTermSelectionPopover__onItemCacheSyncCompleted

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover.selectTerm

- Kind: method
- Signature: (self, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setInitDataS", 
    "selectTerm"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopoverMeta.as_setInitDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopoverMeta.selectTerm

- Kind: method
- Signature: (self, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.STORE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "CONGRATULATIONANIM_BACKLABEL", 
    "CONGRATULATIONANIM_BUYINGLABEL", 
    "CONGRATULATIONANIM_COLLECTIBLELABEL", 
    "CONGRATULATIONANIM_CONFIRMLABEL", 
    "CONGRATULATIONANIM_DESCRIPTIONLABEL_STYLE", 
    "CONGRATULATIONANIM_RESTORELABEL", 
    "CONGRATULATIONANIM_SHOWPREVIEWBTNLABEL", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOT30DAYS", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOT3DAYS", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOT7DAYS", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOTALLDAYS_ENUM", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOTANY", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOTSEASON_EPICCYCLE", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOTSEASON_EPICSEASON", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOTSEASON_RANKEDCYCLE", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOTSEASON_RANKEDSEASON", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOTUNLIM", 
    "RENTALTERMSELECTIONPOPOVER_TITLELABEL", 
    "SELLCONFIRMATIONPOPOVER_PRICELABEL", 
    "SELLCONFIRMATIONPOPOVER_TITLELABEL", 
    "getRentTermDays"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.STORE.getRentTermDays

- Kind: method
- Signature: (cls, days)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.STORE"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.SeasonRentDuration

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

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ShopEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CONFIRM_TRADE_IN", 
    "SELECT_RENT_TERM", 
    "SHOP_ACTIVATED", 
    "SHOP_DATA_UNAVAILABLE", 
    "SHOP_DEACTIVATED", 
    "SHOP_ON_TIMER"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover._NOT_RENT_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.getItemPricesVO

- Kind: function
- Signature: (*itemPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.getMoneyVO

- Kind: function
- Signature: (moneyObj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.isWithinMaxRentTime

- Kind: function
- Signature: (maxRentDuration, rentLeftTime, daysToRent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.parseRentID

- Kind: function
- Signature: (rentID)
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

- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.GameSeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice.isActionPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice.defPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice.price (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money._Money__convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money._copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.extractMoneyDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.getNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.getPositive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.getSetCurrencies (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.getShortage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.getSignValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.hasMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.isCompound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.isCurrencyDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.isSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.iterallitems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.makeFrom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.makeMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.replaceAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.toAbs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.toDictsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.toMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.toNonNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.toSignDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.bpcoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.credits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.crystal (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.currencies (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.equipCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.eventCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.gold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopoverMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopoverMeta.selectTerm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopoverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover._RentalTermSelectionPopover__getInitialVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover._RentalTermSelectionPopover__onItemCacheSyncCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover.selectTerm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover — INHERITS → gui.Scaleform.daapi.view.meta.RentalTermSelectionPopoverMeta.RentalTermSelectionPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.STORE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.STORE.getRentTermDays (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.STORE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.SeasonRentDuration — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ShopEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover — IMPORTS → constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:46Z | runtime_introspection | Read-only REPL inventory: 80 symbols and 79 relationships.
