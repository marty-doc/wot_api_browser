# web.web_client_api.shop.trade runtime API

- Module: web.web_client_api.shop.trade
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:20Z
- Symbols: 82
- Resources: 0

## Runtime symbols

### web.web_client_api.shop.trade

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BoosterBuyer", 
    "Currency", 
    "Field", 
    "GoldToCreditsExchanger", 
    "IGoodiesCache", 
    "IItemsCache", 
    "ModuleBuyer", 
    "PremiumAccountBuyer", 
    "ShopItemType", 
    "SoftException", 
    "SystemMessages", 
    "TradeWebApiMixin", 
    "VehicleBuyer", 
    "W2CSchema", 
    "_BuyItemsSchema", 
    "_CurrencyExchangeSchema", 
    "_EXCHANGER", 
    "_ItemBuySpec", 
    "_currencyExchangeValidator", 
    "absolute_import", 
    "dependency", 
    "itemsSpecValidator", 
    "namedtuple", 
    "parseItemsSpec", 
    "pushMessagesFromResult", 
    "showVehicleReceivedResultMessages", 
    "viewitems", 
    "w2c"
  ]
}

### web.web_client_api.shop.trade.BoosterBuyer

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
    "gui.shared.gui_items.processors.goodies.BoosterTradeProcessor"
  ]
}

### web.web_client_api.shop.trade.BoosterBuyer._getOpPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.BoosterBuyer"
}

### web.web_client_api.shop.trade.BoosterBuyer._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.BoosterBuyer"
}

### web.web_client_api.shop.trade.BoosterBuyer._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.BoosterBuyer"
}

### web.web_client_api.shop.trade.Currency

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

### web.web_client_api.shop.trade.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.Currency"
}

### web.web_client_api.shop.trade.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.Currency"
}

### web.web_client_api.shop.trade.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.Currency"
}

### web.web_client_api.shop.trade.Field

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.trade.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.Field"
}

### web.web_client_api.shop.trade.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.Field"
}

### web.web_client_api.shop.trade.GoldToCreditsExchanger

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

### web.web_client_api.shop.trade.GoldToCreditsExchanger._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.GoldToCreditsExchanger"
}

### web.web_client_api.shop.trade.GoldToCreditsExchanger._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.GoldToCreditsExchanger"
}

### web.web_client_api.shop.trade.GoldToCreditsExchanger._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.GoldToCreditsExchanger"
}

### web.web_client_api.shop.trade.IGoodiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

### web.web_client_api.shop.trade.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache"
}

### web.web_client_api.shop.trade.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache"
}

### web.web_client_api.shop.trade.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache"
}

### web.web_client_api.shop.trade.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache"
}

### web.web_client_api.shop.trade.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache"
}

### web.web_client_api.shop.trade.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache"
}

### web.web_client_api.shop.trade.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache"
}

### web.web_client_api.shop.trade.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache"
}

### web.web_client_api.shop.trade.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache"
}

### web.web_client_api.shop.trade.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache"
}

### web.web_client_api.shop.trade.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache"
}

### web.web_client_api.shop.trade.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache"
}

### web.web_client_api.shop.trade.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache"
}

### web.web_client_api.shop.trade.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache"
}

### web.web_client_api.shop.trade.IItemsCache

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

### web.web_client_api.shop.trade.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.trade.IItemsCache"
}

### web.web_client_api.shop.trade.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IItemsCache"
}

### web.web_client_api.shop.trade.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IItemsCache"
}

### web.web_client_api.shop.trade.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.trade.IItemsCache"
}

### web.web_client_api.shop.trade.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IItemsCache"
}

### web.web_client_api.shop.trade.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IItemsCache"
}

### web.web_client_api.shop.trade.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.trade.IItemsCache"
}

### web.web_client_api.shop.trade.ModuleBuyer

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

### web.web_client_api.shop.trade.ModuleBuyer._getItemCurrencyAndPrice

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.ModuleBuyer"
}

### web.web_client_api.shop.trade.ModuleBuyer._getOpPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.ModuleBuyer"
}

### web.web_client_api.shop.trade.ModuleBuyer._getSysMsgType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.ModuleBuyer"
}

### web.web_client_api.shop.trade.ModuleBuyer._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.ModuleBuyer"
}

### web.web_client_api.shop.trade.ModuleBuyer._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.ModuleBuyer"
}

### web.web_client_api.shop.trade.PremiumAccountBuyer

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

### web.web_client_api.shop.trade.PremiumAccountBuyer._PremiumAccountBuyer__getConfirmator

- Kind: method
- Signature: (self, withoutBenefits, period, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.PremiumAccountBuyer"
}

### web.web_client_api.shop.trade.PremiumAccountBuyer._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.PremiumAccountBuyer"
}

### web.web_client_api.shop.trade.PremiumAccountBuyer._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.PremiumAccountBuyer"
}

### web.web_client_api.shop.trade.PremiumAccountBuyer._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.PremiumAccountBuyer"
}

### web.web_client_api.shop.trade.ShopItemType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ATTACHMENT", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "CAMOUFLAGE", 
    "CREW", 
    "CREW_BOOKS", 
    "DECAL", 
    "DEVICE", 
    "EMBLEM", 
    "ENHANCEMENT", 
    "EQUIPMENT", 
    "INSCRIPTION", 
    "MODIFICATION", 
    "MODULE", 
    "PAINT", 
    "PREMIUM", 
    "PROJECTION_DECAL", 
    "SHELL", 
    "STYLE", 
    "VEHICLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### web.web_client_api.shop.trade.SoftException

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

### web.web_client_api.shop.trade.TradeWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_TradeWebApiMixin__makeResult", 
    "_goodiesCache", 
    "_itemsCache", 
    "buyItems", 
    "exchange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.trade.TradeWebApiMixin._TradeWebApiMixin__makeResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.TradeWebApiMixin"
}

### web.web_client_api.shop.trade.TradeWebApiMixin.buyItems

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.TradeWebApiMixin"
}

### web.web_client_api.shop.trade.TradeWebApiMixin.exchange

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.TradeWebApiMixin"
}

### web.web_client_api.shop.trade.VehicleBuyer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_errorHandler", 
    "_getApplyingConsumables", 
    "_getPluginsList", 
    "_getPrice", 
    "_getSysMsgType", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleReceiveProcessor"
  ]
}

### web.web_client_api.shop.trade.VehicleBuyer._errorHandler

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.VehicleBuyer"
}

### web.web_client_api.shop.trade.VehicleBuyer._getApplyingConsumables

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.VehicleBuyer"
}

### web.web_client_api.shop.trade.VehicleBuyer._getPluginsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.VehicleBuyer"
}

### web.web_client_api.shop.trade.VehicleBuyer._getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.VehicleBuyer"
}

### web.web_client_api.shop.trade.VehicleBuyer._getSysMsgType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.VehicleBuyer"
}

### web.web_client_api.shop.trade.VehicleBuyer._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.VehicleBuyer"
}

### web.web_client_api.shop.trade.VehicleBuyer._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.VehicleBuyer"
}

### web.web_client_api.shop.trade.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### web.web_client_api.shop.trade._BuyItemsSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "items"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.shop.trade._CurrencyExchangeSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "currencies"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.shop.trade._ItemBuySpec

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ItemBuySpec(type, id, count)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "count", 
    "id", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### web.web_client_api.shop.trade._ItemBuySpec._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade._ItemBuySpec"
}

### web.web_client_api.shop.trade._ItemBuySpec._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ItemBuySpec object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade._ItemBuySpec"
}

### web.web_client_api.shop.trade._ItemBuySpec._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ItemBuySpec object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade._ItemBuySpec"
}

### web.web_client_api.shop.trade._ItemBuySpec.count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.trade._ItemBuySpec"
}

### web.web_client_api.shop.trade._ItemBuySpec.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.trade._ItemBuySpec"
}

### web.web_client_api.shop.trade._ItemBuySpec.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.trade._ItemBuySpec"
}

### web.web_client_api.shop.trade._currencyExchangeValidator

- Kind: function
- Signature: (_, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.shop.trade.itemsSpecValidator

- Kind: function
- Signature: (specList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.shop.trade.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.shop.trade.parseItemsSpec

- Kind: function
- Signature: (specList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.shop.trade.pushMessagesFromResult

- Kind: function
- Signature: (resultMsg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.shop.trade.showVehicleReceivedResultMessages

- Kind: function
- Signature: (result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.shop.trade.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.shop.trade.w2c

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

- web.web_client_api.shop.trade.BoosterBuyer — DECLARES_METHOD → web.web_client_api.shop.trade.BoosterBuyer._getOpPrice (Runtime class dictionary)
- web.web_client_api.shop.trade.BoosterBuyer — DECLARES_METHOD → web.web_client_api.shop.trade.BoosterBuyer._request (Runtime class dictionary)
- web.web_client_api.shop.trade.BoosterBuyer — DECLARES_METHOD → web.web_client_api.shop.trade.BoosterBuyer._successHandler (Runtime class dictionary)
- web.web_client_api.shop.trade.BoosterBuyer — INHERITS → gui.shared.gui_items.processors.goodies.BoosterTradeProcessor (Runtime class __bases__)
- web.web_client_api.shop.trade.Currency — DECLARES_METHOD → web.web_client_api.shop.trade.Currency.convertExternal (Runtime class dictionary)
- web.web_client_api.shop.trade.Currency — DECLARES_METHOD → web.web_client_api.shop.trade.Currency.currencyExternalName (Runtime class dictionary)
- web.web_client_api.shop.trade.Currency — DECLARES_METHOD → web.web_client_api.shop.trade.Currency.currencyInternalName (Runtime class dictionary)
- web.web_client_api.shop.trade.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.shop.trade.Field — DECLARES_METHOD → web.web_client_api.shop.trade.Field.hasType (Runtime class dictionary)
- web.web_client_api.shop.trade.Field — DECLARES_METHOD → web.web_client_api.shop.trade.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.shop.trade.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.trade.GoldToCreditsExchanger — DECLARES_METHOD → web.web_client_api.shop.trade.GoldToCreditsExchanger._errorHandler (Runtime class dictionary)
- web.web_client_api.shop.trade.GoldToCreditsExchanger — DECLARES_METHOD → web.web_client_api.shop.trade.GoldToCreditsExchanger._request (Runtime class dictionary)
- web.web_client_api.shop.trade.GoldToCreditsExchanger — DECLARES_METHOD → web.web_client_api.shop.trade.GoldToCreditsExchanger._successHandler (Runtime class dictionary)
- web.web_client_api.shop.trade.GoldToCreditsExchanger — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- web.web_client_api.shop.trade.IGoodiesCache — DECLARES_METHOD → web.web_client_api.shop.trade.IGoodiesCache.clear (Runtime class dictionary)
- web.web_client_api.shop.trade.IGoodiesCache — DECLARES_METHOD → web.web_client_api.shop.trade.IGoodiesCache.fini (Runtime class dictionary)
- web.web_client_api.shop.trade.IGoodiesCache — DECLARES_METHOD → web.web_client_api.shop.trade.IGoodiesCache.getDemountKit (Runtime class dictionary)
- web.web_client_api.shop.trade.IGoodiesCache — DECLARES_METHOD → web.web_client_api.shop.trade.IGoodiesCache.getDemountKits (Runtime class dictionary)
- web.web_client_api.shop.trade.IGoodiesCache — DECLARES_METHOD → web.web_client_api.shop.trade.IGoodiesCache.getDiscount (Runtime class dictionary)
- web.web_client_api.shop.trade.IGoodiesCache — DECLARES_METHOD → web.web_client_api.shop.trade.IGoodiesCache.getDiscounts (Runtime class dictionary)
- web.web_client_api.shop.trade.IGoodiesCache — DECLARES_METHOD → web.web_client_api.shop.trade.IGoodiesCache.getGoodie (Runtime class dictionary)
- web.web_client_api.shop.trade.IGoodiesCache — DECLARES_METHOD → web.web_client_api.shop.trade.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- web.web_client_api.shop.trade.IGoodiesCache — DECLARES_METHOD → web.web_client_api.shop.trade.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- web.web_client_api.shop.trade.IGoodiesCache — DECLARES_METHOD → web.web_client_api.shop.trade.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- web.web_client_api.shop.trade.IGoodiesCache — DECLARES_METHOD → web.web_client_api.shop.trade.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- web.web_client_api.shop.trade.IGoodiesCache — DECLARES_METHOD → web.web_client_api.shop.trade.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- web.web_client_api.shop.trade.IGoodiesCache — DECLARES_METHOD → web.web_client_api.shop.trade.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- web.web_client_api.shop.trade.IGoodiesCache — DECLARES_METHOD → web.web_client_api.shop.trade.IGoodiesCache.init (Runtime class dictionary)
- web.web_client_api.shop.trade.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- web.web_client_api.shop.trade.IItemsCache — DECLARES_METHOD → web.web_client_api.shop.trade.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.shop.trade.IItemsCache — DECLARES_METHOD → web.web_client_api.shop.trade.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.shop.trade.IItemsCache — DECLARES_METHOD → web.web_client_api.shop.trade.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.shop.trade.IItemsCache — DECLARES_METHOD → web.web_client_api.shop.trade.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.shop.trade.IItemsCache — DECLARES_PROPERTY → web.web_client_api.shop.trade.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.shop.trade.IItemsCache — DECLARES_PROPERTY → web.web_client_api.shop.trade.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.shop.trade.IItemsCache — DECLARES_PROPERTY → web.web_client_api.shop.trade.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.shop.trade.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.shop.trade.ModuleBuyer — DECLARES_METHOD → web.web_client_api.shop.trade.ModuleBuyer._getItemCurrencyAndPrice (Runtime class dictionary)
- web.web_client_api.shop.trade.ModuleBuyer — DECLARES_METHOD → web.web_client_api.shop.trade.ModuleBuyer._getOpPrice (Runtime class dictionary)
- web.web_client_api.shop.trade.ModuleBuyer — DECLARES_METHOD → web.web_client_api.shop.trade.ModuleBuyer._getSysMsgType (Runtime class dictionary)
- web.web_client_api.shop.trade.ModuleBuyer — DECLARES_METHOD → web.web_client_api.shop.trade.ModuleBuyer._request (Runtime class dictionary)
- web.web_client_api.shop.trade.ModuleBuyer — DECLARES_METHOD → web.web_client_api.shop.trade.ModuleBuyer._successHandler (Runtime class dictionary)
- web.web_client_api.shop.trade.ModuleBuyer — INHERITS → gui.shared.gui_items.processors.module.ModuleTradeProcessor (Runtime class __bases__)
- web.web_client_api.shop.trade.PremiumAccountBuyer — DECLARES_METHOD → web.web_client_api.shop.trade.PremiumAccountBuyer._PremiumAccountBuyer__getConfirmator (Runtime class dictionary)
- web.web_client_api.shop.trade.PremiumAccountBuyer — DECLARES_METHOD → web.web_client_api.shop.trade.PremiumAccountBuyer._errorHandler (Runtime class dictionary)
- web.web_client_api.shop.trade.PremiumAccountBuyer — DECLARES_METHOD → web.web_client_api.shop.trade.PremiumAccountBuyer._request (Runtime class dictionary)
- web.web_client_api.shop.trade.PremiumAccountBuyer — DECLARES_METHOD → web.web_client_api.shop.trade.PremiumAccountBuyer._successHandler (Runtime class dictionary)
- web.web_client_api.shop.trade.PremiumAccountBuyer — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- web.web_client_api.shop.trade.ShopItemType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.shop.trade.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- web.web_client_api.shop.trade.TradeWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.trade.TradeWebApiMixin._TradeWebApiMixin__makeResult (Runtime class dictionary)
- web.web_client_api.shop.trade.TradeWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.trade.TradeWebApiMixin.buyItems (Runtime class dictionary)
- web.web_client_api.shop.trade.TradeWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.trade.TradeWebApiMixin.exchange (Runtime class dictionary)
- web.web_client_api.shop.trade.TradeWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.trade.VehicleBuyer — DECLARES_METHOD → web.web_client_api.shop.trade.VehicleBuyer._errorHandler (Runtime class dictionary)
- web.web_client_api.shop.trade.VehicleBuyer — DECLARES_METHOD → web.web_client_api.shop.trade.VehicleBuyer._getApplyingConsumables (Runtime class dictionary)
- web.web_client_api.shop.trade.VehicleBuyer — DECLARES_METHOD → web.web_client_api.shop.trade.VehicleBuyer._getPluginsList (Runtime class dictionary)
- web.web_client_api.shop.trade.VehicleBuyer — DECLARES_METHOD → web.web_client_api.shop.trade.VehicleBuyer._getPrice (Runtime class dictionary)
- web.web_client_api.shop.trade.VehicleBuyer — DECLARES_METHOD → web.web_client_api.shop.trade.VehicleBuyer._getSysMsgType (Runtime class dictionary)
- web.web_client_api.shop.trade.VehicleBuyer — DECLARES_METHOD → web.web_client_api.shop.trade.VehicleBuyer._request (Runtime class dictionary)
- web.web_client_api.shop.trade.VehicleBuyer — DECLARES_METHOD → web.web_client_api.shop.trade.VehicleBuyer._successHandler (Runtime class dictionary)
- web.web_client_api.shop.trade.VehicleBuyer — INHERITS → gui.shared.gui_items.processors.vehicle.VehicleReceiveProcessor (Runtime class __bases__)
- web.web_client_api.shop.trade.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.shop.trade._BuyItemsSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.shop.trade._CurrencyExchangeSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.shop.trade._ItemBuySpec — DECLARES_METHOD → web.web_client_api.shop.trade._ItemBuySpec._asdict (Runtime class dictionary)
- web.web_client_api.shop.trade._ItemBuySpec — DECLARES_METHOD → web.web_client_api.shop.trade._ItemBuySpec._make (Runtime class dictionary)
- web.web_client_api.shop.trade._ItemBuySpec — DECLARES_METHOD → web.web_client_api.shop.trade._ItemBuySpec._replace (Runtime class dictionary)
- web.web_client_api.shop.trade._ItemBuySpec — DECLARES_PROPERTY → web.web_client_api.shop.trade._ItemBuySpec.count (Runtime property descriptor)
- web.web_client_api.shop.trade._ItemBuySpec — DECLARES_PROPERTY → web.web_client_api.shop.trade._ItemBuySpec.id (Runtime property descriptor)
- web.web_client_api.shop.trade._ItemBuySpec — DECLARES_PROPERTY → web.web_client_api.shop.trade._ItemBuySpec.type (Runtime property descriptor)
- web.web_client_api.shop.trade._ItemBuySpec — INHERITS → __builtin__.tuple (Runtime class __bases__)
- web.web_client_api.shop.trade — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- web.web_client_api.shop.trade — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:20Z | runtime_introspection | Read-only REPL inventory: 82 symbols and 75 relationships.
