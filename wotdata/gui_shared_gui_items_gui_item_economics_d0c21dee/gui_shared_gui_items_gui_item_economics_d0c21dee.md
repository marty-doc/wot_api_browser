# gui.shared.gui_items.gui_item_economics runtime API

- Module: gui.shared.gui_items.gui_item_economics
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:11Z
- Symbols: 92
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.gui_item_economics

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "ActualPrice", 
    "Currency", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "ITEM_PRICES_EMPTY", 
    "ITEM_PRICE_EMPTY", 
    "ITEM_PRICE_ZERO", 
    "ItemPrice", 
    "ItemPrices", 
    "MONEY_UNDEFINED", 
    "Money", 
    "ZERO_MONEY", 
    "_DisplayPrice", 
    "absolute_import", 
    "cmpByCurrencyWeight", 
    "dependency", 
    "division", 
    "getActionPrc", 
    "getItemBuyPrice", 
    "getMinRentItemPrice", 
    "getPriceTypeAndValue", 
    "getVehicleBattleBoostersLayoutPrice", 
    "getVehicleConsumablesLayoutPrice", 
    "getVehicleOptionalDevicesLayoutPrice", 
    "getVehicleShellsLayoutPrice", 
    "isItemBuyPriceAvailable", 
    "namedtuple", 
    "typing"
  ]
}

### gui.shared.gui_items.gui_item_economics.ActualPrice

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

### gui.shared.gui_items.gui_item_economics.Currency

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

### gui.shared.gui_items.gui_item_economics.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Currency"
}

### gui.shared.gui_items.gui_item_economics.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Currency"
}

### gui.shared.gui_items.gui_item_economics.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Currency"
}

### gui.shared.gui_items.gui_item_economics.GUI_ITEM_TYPE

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

### gui.shared.gui_items.gui_item_economics.IItemsCache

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

### gui.shared.gui_items.gui_item_economics.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics.IItemsCache"
}

### gui.shared.gui_items.gui_item_economics.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.IItemsCache"
}

### gui.shared.gui_items.gui_item_economics.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.IItemsCache"
}

### gui.shared.gui_items.gui_item_economics.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics.IItemsCache"
}

### gui.shared.gui_items.gui_item_economics.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.IItemsCache"
}

### gui.shared.gui_items.gui_item_economics.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.IItemsCache"
}

### gui.shared.gui_items.gui_item_economics.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics.IItemsCache"
}

### gui.shared.gui_items.gui_item_economics.ItemPrice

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

### gui.shared.gui_items.gui_item_economics.ItemPrice.defPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrice"
}

### gui.shared.gui_items.gui_item_economics.ItemPrice.getActionPrc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrice"
}

### gui.shared.gui_items.gui_item_economics.ItemPrice.getActionPrcAsMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrice"
}

### gui.shared.gui_items.gui_item_economics.ItemPrice.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrice"
}

### gui.shared.gui_items.gui_item_economics.ItemPrice.isActionPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrice"
}

### gui.shared.gui_items.gui_item_economics.ItemPrice.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrice"
}

### gui.shared.gui_items.gui_item_economics.ItemPrice.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrice"
}

### gui.shared.gui_items.gui_item_economics.ItemPrices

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

### gui.shared.gui_items.gui_item_economics.ItemPrices._priceValueGenerator

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrices"
}

### gui.shared.gui_items.gui_item_economics.ItemPrices.getMaxValuesAsMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrices"
}

### gui.shared.gui_items.gui_item_economics.ItemPrices.getMinItemPriceByCurrency

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrices"
}

### gui.shared.gui_items.gui_item_economics.ItemPrices.getSum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrices"
}

### gui.shared.gui_items.gui_item_economics.ItemPrices.hasAltPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrices"
}

### gui.shared.gui_items.gui_item_economics.ItemPrices.hasPriceIn

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrices"
}

### gui.shared.gui_items.gui_item_economics.ItemPrices.itemAltPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrices"
}

### gui.shared.gui_items.gui_item_economics.ItemPrices.itemPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrices"
}

### gui.shared.gui_items.gui_item_economics.ItemPrices.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrices"
}

### gui.shared.gui_items.gui_item_economics.Money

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

### gui.shared.gui_items.gui_item_economics.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

### gui.shared.gui_items.gui_item_economics._DisplayPrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PriceTuple(type, cost)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "cost", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.gui_items.gui_item_economics._DisplayPrice._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics._DisplayPrice"
}

### gui.shared.gui_items.gui_item_economics._DisplayPrice._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PriceTuple object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics._DisplayPrice"
}

### gui.shared.gui_items.gui_item_economics._DisplayPrice._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PriceTuple object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.gui_item_economics._DisplayPrice"
}

### gui.shared.gui_items.gui_item_economics._DisplayPrice.cost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics._DisplayPrice"
}

### gui.shared.gui_items.gui_item_economics._DisplayPrice.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics._DisplayPrice"
}

### gui.shared.gui_items.gui_item_economics.cmpByCurrencyWeight

- Kind: function
- Signature: (p1, p2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.gui_item_economics.getActionPrc

- Kind: function
- Signature: (price, defaultPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.gui_item_economics.getItemBuyPrice

- Kind: function
- Signature: (item, currency, shop)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.gui_item_economics.getMinRentItemPrice

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.gui_item_economics.getPriceTypeAndValue

- Kind: function
- Signature: (item, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.gui_item_economics.getVehicleBattleBoostersLayoutPrice

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.gui_item_economics.getVehicleConsumablesLayoutPrice

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.gui_item_economics.getVehicleOptionalDevicesLayoutPrice

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.gui_item_economics.getVehicleShellsLayoutPrice

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.gui_item_economics.isItemBuyPriceAvailable

- Kind: function
- Signature: (item, itemPrice, shop)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.gui_item_economics.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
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

- gui.shared.gui_items.gui_item_economics.ActualPrice — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.gui_item_economics.Currency — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Currency.convertExternal (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Currency — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Currency — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.gui_item_economics.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.gui_item_economics.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.IItemsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.IItemsCache.init (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.IItemsCache.update (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.gui_item_economics.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.gui_item_economics.IItemsCache.items (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.gui_item_economics.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.gui_items.gui_item_economics.ItemPrices — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.ItemPrices._priceValueGenerator (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.ItemPrices — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.ItemPrices.getMaxValuesAsMoney (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.ItemPrices — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.ItemPrices.getMinItemPriceByCurrency (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.ItemPrices — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.ItemPrices.getSum (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.ItemPrices — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.ItemPrices.hasAltPrice (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.ItemPrices — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.ItemPrices.hasPriceIn (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.ItemPrices — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.ItemPrices.iteritems (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.ItemPrices — DECLARES_PROPERTY → gui.shared.gui_items.gui_item_economics.ItemPrices.itemAltPrice (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics.ItemPrices — DECLARES_PROPERTY → gui.shared.gui_items.gui_item_economics.ItemPrices.itemPrice (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics.ItemPrices — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.gui_item_economics.ItemPrice — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.ItemPrice — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.ItemPrice — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.ItemPrice.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.ItemPrice — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.ItemPrice.isActionPrice (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.ItemPrice — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.ItemPrice.isDefined (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.ItemPrice — DECLARES_PROPERTY → gui.shared.gui_items.gui_item_economics.ItemPrice.defPrice (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics.ItemPrice — DECLARES_PROPERTY → gui.shared.gui_items.gui_item_economics.ItemPrice.price (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics.ItemPrice — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money._Money__convert (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money._copy (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money._setValue (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.apply (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.copy (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.exchange (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.get (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.getNegative (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.getPositive (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.getShortage (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.getSignValue (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.hasMoney (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.isCompound (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.isDefined (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.isSet (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.items (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.iterallitems (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.iteritems (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.makeFrom (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.makeMoney (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.replace (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.replaceAll (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.toAbs (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.toDict (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.toDictsList (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.toNonNegative (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics.Money.toSignDict (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_PROPERTY → gui.shared.gui_items.gui_item_economics.Money.bpcoin (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_PROPERTY → gui.shared.gui_items.gui_item_economics.Money.credits (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_PROPERTY → gui.shared.gui_items.gui_item_economics.Money.crystal (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_PROPERTY → gui.shared.gui_items.gui_item_economics.Money.currencies (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_PROPERTY → gui.shared.gui_items.gui_item_economics.Money.equipCoin (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_PROPERTY → gui.shared.gui_items.gui_item_economics.Money.eventCoin (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics.Money — DECLARES_PROPERTY → gui.shared.gui_items.gui_item_economics.Money.gold (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.gui_item_economics._DisplayPrice — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics._DisplayPrice._asdict (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics._DisplayPrice — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics._DisplayPrice._make (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics._DisplayPrice — DECLARES_METHOD → gui.shared.gui_items.gui_item_economics._DisplayPrice._replace (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics._DisplayPrice — DECLARES_PROPERTY → gui.shared.gui_items.gui_item_economics._DisplayPrice.cost (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics._DisplayPrice — DECLARES_PROPERTY → gui.shared.gui_items.gui_item_economics._DisplayPrice.type (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics._DisplayPrice — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.gui_item_economics — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.gui_item_economics — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:11Z | runtime_introspection | Read-only REPL inventory: 92 symbols and 82 relationships.
