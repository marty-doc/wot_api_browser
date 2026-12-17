# web.web_client_api.shop.trade runtime API

- Module: web.web_client_api.shop.trade
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:41Z
- Symbols: 82
- Resources: 0

## Runtime symbols

### web.web_client_api.shop.trade

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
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
  "attribute_count": 3, 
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
  "owner_class": "web.web_client_api.shop.trade.BoosterBuyer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/goodies.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.BoosterBuyer._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.BoosterBuyer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/goodies.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.BoosterBuyer._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.BoosterBuyer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/goodies.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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
  "owner_class": "web.web_client_api.shop.trade.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### web.web_client_api.shop.trade.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.Field

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "web.web_client_api.shop.trade.Field", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.Field", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.GoldToCreditsExchanger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "web.web_client_api.shop.trade.GoldToCreditsExchanger", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.GoldToCreditsExchanger._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.GoldToCreditsExchanger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.GoldToCreditsExchanger._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.GoldToCreditsExchanger", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.IGoodiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "demountKitID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "discoutID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mentoringLicenseID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "recertificationFormID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "owner_class": "web.web_client_api.shop.trade.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "web.web_client_api.shop.trade.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 5, 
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
  "owner_class": "web.web_client_api.shop.trade.ModuleBuyer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.ModuleBuyer._getOpPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.ModuleBuyer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.ModuleBuyer._getSysMsgType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.ModuleBuyer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.ModuleBuyer._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.ModuleBuyer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.ModuleBuyer._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.ModuleBuyer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.PremiumAccountBuyer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "web.web_client_api.shop.trade.PremiumAccountBuyer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "withoutBenefits", 
      "period", 
      "price"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.PremiumAccountBuyer._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.PremiumAccountBuyer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.PremiumAccountBuyer._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.PremiumAccountBuyer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.PremiumAccountBuyer._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.PremiumAccountBuyer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.ShopItemType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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
  "attribute_count": 0, 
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
  "attribute_count": 5, 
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
  "owner_class": "web.web_client_api.shop.trade.TradeWebApiMixin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "itemType", 
      "itemId", 
      "success", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "error"
    ], 
    "filename": "scripts/client/web/web_client_api/shop/trade.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.TradeWebApiMixin.buyItems

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.TradeWebApiMixin", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.shop.trade.TradeWebApiMixin.exchange

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.TradeWebApiMixin", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.shop.trade.VehicleBuyer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "web.web_client_api.shop.trade.VehicleBuyer", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.shop.trade.VehicleBuyer._getApplyingConsumables

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.VehicleBuyer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.VehicleBuyer._getPluginsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.VehicleBuyer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.VehicleBuyer._getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.VehicleBuyer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.VehicleBuyer._getSysMsgType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.VehicleBuyer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.VehicleBuyer._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.VehicleBuyer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.VehicleBuyer._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade.VehicleBuyer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "attribute_count": 3, 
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
  "attribute_count": 3, 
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
  "attribute_count": 7, 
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
  "owner_class": "web.web_client_api.shop.trade._ItemBuySpec", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade._ItemBuySpec._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ItemBuySpec object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade._ItemBuySpec", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade._ItemBuySpec._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ItemBuySpec object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.trade._ItemBuySpec", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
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
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "_", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/trade.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.itemsSpecValidator

- Kind: function
- Signature: (specList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "specList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/trade.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.shop.trade.parseItemsSpec

- Kind: function
- Signature: (specList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "specList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/trade.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.pushMessagesFromResult

- Kind: function
- Signature: (resultMsg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "resultMsg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/SystemMessages.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.showVehicleReceivedResultMessages

- Kind: function
- Signature: (result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.trade.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### web.web_client_api.shop.trade.w2c

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "schema", 
      "name", 
      "finiHandlerName"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

- 2026-12-17T13:15:41Z | runtime_introspection | Read-only REPL inventory: 82 symbols and 75 relationships.
