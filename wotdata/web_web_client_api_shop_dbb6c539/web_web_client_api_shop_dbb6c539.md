# web.web_client_api.shop runtime API

- Module: web.web_client_api.shop
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:37Z
- Symbols: 55
- Resources: 0

## Runtime symbols

### web.web_client_api.shop

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ActionsWebApiMixin", 
    "BalanceWebApiMixin", 
    "BoostersInfoWebApiMixin", 
    "ItemsWebApiMixin", 
    "RenewableSubWebApiMixin", 
    "SettingsWebApiMixin", 
    "ShopWebApi", 
    "TelecomRentalsWebApiMixin", 
    "TradeWebApiMixin", 
    "UnifiedTradeInWebApiMixin", 
    "absolute_import", 
    "actions", 
    "boosters", 
    "common", 
    "crew", 
    "formatters", 
    "renewable_subscription", 
    "stats", 
    "stock", 
    "telecom_rentals", 
    "trade", 
    "unified_trade_in", 
    "w2capi"
  ]
}

### web.web_client_api.shop.ActionsWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "eventsCache", 
    "getActions"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.ActionsWebApiMixin.getActions

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.ActionsWebApiMixin", 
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

### web.web_client_api.shop.BalanceWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BalanceWebApiMixin__entitlementsController", 
    "_BalanceWebApiMixin__forceUpdateEntitlementsCache", 
    "_BalanceWebApiMixin__wallet", 
    "getBalance", 
    "getCollectionNations", 
    "getInventoryEntitlements", 
    "getPremiumInfo", 
    "getStats", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.BalanceWebApiMixin._BalanceWebApiMixin__forceUpdateEntitlementsCache

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.BalanceWebApiMixin", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.shop.BalanceWebApiMixin.getBalance

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.BalanceWebApiMixin", 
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

### web.web_client_api.shop.BalanceWebApiMixin.getCollectionNations

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.BalanceWebApiMixin", 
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

### web.web_client_api.shop.BalanceWebApiMixin.getInventoryEntitlements

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.BalanceWebApiMixin", 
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

### web.web_client_api.shop.BalanceWebApiMixin.getPremiumInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.BalanceWebApiMixin", 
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

### web.web_client_api.shop.BalanceWebApiMixin.getStats

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.BalanceWebApiMixin", 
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

### web.web_client_api.shop.BoostersInfoWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_BoostersInfoWebApiMixin__goodiesCache", 
    "getActiveBoosters"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.BoostersInfoWebApiMixin.getActiveBoosters

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.BoostersInfoWebApiMixin", 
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

### web.web_client_api.shop.ItemsWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_ItemsWebApiMixin__collectBoosters", 
    "_ItemsWebApiMixin__collectCrew", 
    "_ItemsWebApiMixin__collectGuiItems", 
    "_ItemsWebApiMixin__collectInstalledEnhancements", 
    "_ItemsWebApiMixin__collectInventoryEnhancements", 
    "_ItemsWebApiMixin__collectItems", 
    "_ItemsWebApiMixin__collectPremiumPacks", 
    "_ItemsWebApiMixin__getCompatVehicles", 
    "_ItemsWebApiMixin__getFittedVehicles", 
    "_ItemsWebApiMixin__getFormatter", 
    "_ItemsWebApiMixin__getItemByCD", 
    "_ItemsWebApiMixin__goodiesCache", 
    "_ItemsWebApiMixin__itemsCache", 
    "_ItemsWebApiMixin__makeFormatterKey", 
    "getItemByCD", 
    "getItems", 
    "getItemsByCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.ItemsWebApiMixin._ItemsWebApiMixin__collectBoosters

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.ItemsWebApiMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/stock.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.ItemsWebApiMixin._ItemsWebApiMixin__collectCrew

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.ItemsWebApiMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/stock.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.ItemsWebApiMixin._ItemsWebApiMixin__collectGuiItems

- Kind: method
- Signature: (self, itemType, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.ItemsWebApiMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemType", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/stock.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.ItemsWebApiMixin._ItemsWebApiMixin__collectInstalledEnhancements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.ItemsWebApiMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/stock.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.ItemsWebApiMixin._ItemsWebApiMixin__collectInventoryEnhancements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.ItemsWebApiMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/stock.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.ItemsWebApiMixin._ItemsWebApiMixin__collectItems

- Kind: method
- Signature: (self, itemType, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.ItemsWebApiMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemType", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/stock.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.ItemsWebApiMixin._ItemsWebApiMixin__collectPremiumPacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.ItemsWebApiMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/stock.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.ItemsWebApiMixin._ItemsWebApiMixin__getCompatVehicles

- Kind: method
- Signature: (self, itemType, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.ItemsWebApiMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemType", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/stock.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.ItemsWebApiMixin._ItemsWebApiMixin__getFittedVehicles

- Kind: method
- Signature: (self, itemType, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.ItemsWebApiMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemType", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/stock.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.ItemsWebApiMixin._ItemsWebApiMixin__getFormatter

- Kind: method
- Signature: (self, itemType, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.ItemsWebApiMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemType", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/stock.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.ItemsWebApiMixin._ItemsWebApiMixin__getItemByCD

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.ItemsWebApiMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cd", 
      "allowedFields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/shop/stock.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.ItemsWebApiMixin._ItemsWebApiMixin__makeFormatterKey

- Kind: method
- Signature: (self, itemType, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.ItemsWebApiMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemType", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/stock.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.ItemsWebApiMixin.getItemByCD

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.ItemsWebApiMixin", 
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

### web.web_client_api.shop.ItemsWebApiMixin.getItems

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.ItemsWebApiMixin", 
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

### web.web_client_api.shop.ItemsWebApiMixin.getItemsByCD

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.ItemsWebApiMixin", 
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

### web.web_client_api.shop.RenewableSubWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_wotPlusCtrl", 
    "getSubscriptionInfo", 
    "handleSubscriptionInfoWindow"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.RenewableSubWebApiMixin.getSubscriptionInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.RenewableSubWebApiMixin", 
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

### web.web_client_api.shop.RenewableSubWebApiMixin.handleSubscriptionInfoWindow

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.RenewableSubWebApiMixin", 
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

### web.web_client_api.shop.SettingsWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "getSetting", 
    "getSettings", 
    "remove", 
    "setSetting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.SettingsWebApiMixin.clear

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.SettingsWebApiMixin", 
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

### web.web_client_api.shop.SettingsWebApiMixin.getSetting

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.SettingsWebApiMixin", 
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

### web.web_client_api.shop.SettingsWebApiMixin.getSettings

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.SettingsWebApiMixin", 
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

### web.web_client_api.shop.SettingsWebApiMixin.remove

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.SettingsWebApiMixin", 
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

### web.web_client_api.shop.SettingsWebApiMixin.setSetting

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.SettingsWebApiMixin", 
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

### web.web_client_api.shop.ShopWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.shop.actions.ActionsWebApiMixin", 
    "web.web_client_api.shop.stats.BalanceWebApiMixin", 
    "web.web_client_api.shop.stock.ItemsWebApiMixin", 
    "web.web_client_api.shop.trade.TradeWebApiMixin", 
    "web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin", 
    "web.web_client_api.shop.boosters.BoostersInfoWebApiMixin", 
    "web.web_client_api.shop.renewable_subscription.RenewableSubWebApiMixin", 
    "web.web_client_api.shop.telecom_rentals.TelecomRentalsWebApiMixin", 
    "web.web_client_api.shop.common.SettingsWebApiMixin"
  ]
}

### web.web_client_api.shop.ShopWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.ShopWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.TelecomRentalsWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getTelecomRentalsInfo", 
    "telecomRentDelayed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.TelecomRentalsWebApiMixin.getTelecomRentalsInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.TelecomRentalsWebApiMixin", 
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

### web.web_client_api.shop.TelecomRentalsWebApiMixin.telecomRentDelayed

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.TelecomRentalsWebApiMixin", 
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

### web.web_client_api.shop.TradeWebApiMixin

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

### web.web_client_api.shop.TradeWebApiMixin._TradeWebApiMixin__makeResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.TradeWebApiMixin", 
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

### web.web_client_api.shop.TradeWebApiMixin.buyItems

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.TradeWebApiMixin", 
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

### web.web_client_api.shop.TradeWebApiMixin.exchange

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.TradeWebApiMixin", 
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

### web.web_client_api.shop.UnifiedTradeInWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_TO_SHOP_VEHICLE_STATES", 
    "_getBuyVehicleFormatter", 
    "_getSellVehicleFormatter", 
    "_itemsCache", 
    "_tradeIn", 
    "executeUnifiedTradeIn", 
    "getUnifiedTradeInEnabled", 
    "getUnifiedTradeInInfo", 
    "setUnifiedTradeInVehicleToBuy", 
    "setUnifiedTradeInVehicleToSell"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.UnifiedTradeInWebApiMixin._getBuyVehicleFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.UnifiedTradeInWebApiMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/unified_trade_in.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.UnifiedTradeInWebApiMixin._getSellVehicleFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.UnifiedTradeInWebApiMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/unified_trade_in.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.UnifiedTradeInWebApiMixin.executeUnifiedTradeIn

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.UnifiedTradeInWebApiMixin", 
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

### web.web_client_api.shop.UnifiedTradeInWebApiMixin.getUnifiedTradeInEnabled

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.UnifiedTradeInWebApiMixin", 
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

### web.web_client_api.shop.UnifiedTradeInWebApiMixin.getUnifiedTradeInInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.UnifiedTradeInWebApiMixin", 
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

### web.web_client_api.shop.UnifiedTradeInWebApiMixin.setUnifiedTradeInVehicleToBuy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.UnifiedTradeInWebApiMixin", 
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

### web.web_client_api.shop.UnifiedTradeInWebApiMixin.setUnifiedTradeInVehicleToSell

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.UnifiedTradeInWebApiMixin", 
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

### web.web_client_api.shop.w2capi

- Kind: function
- Signature: (name=, key=, finiHandlerName=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "name", 
      "key", 
      "finiHandlerName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 383, 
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

- web.web_client_api.shop.ActionsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.ActionsWebApiMixin.getActions (Runtime class dictionary)
- web.web_client_api.shop.ActionsWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.BalanceWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.BalanceWebApiMixin._BalanceWebApiMixin__forceUpdateEntitlementsCache (Runtime class dictionary)
- web.web_client_api.shop.BalanceWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.BalanceWebApiMixin.getBalance (Runtime class dictionary)
- web.web_client_api.shop.BalanceWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.BalanceWebApiMixin.getCollectionNations (Runtime class dictionary)
- web.web_client_api.shop.BalanceWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.BalanceWebApiMixin.getInventoryEntitlements (Runtime class dictionary)
- web.web_client_api.shop.BalanceWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.BalanceWebApiMixin.getPremiumInfo (Runtime class dictionary)
- web.web_client_api.shop.BalanceWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.BalanceWebApiMixin.getStats (Runtime class dictionary)
- web.web_client_api.shop.BalanceWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.BoostersInfoWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.BoostersInfoWebApiMixin.getActiveBoosters (Runtime class dictionary)
- web.web_client_api.shop.BoostersInfoWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.ItemsWebApiMixin._ItemsWebApiMixin__collectBoosters (Runtime class dictionary)
- web.web_client_api.shop.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.ItemsWebApiMixin._ItemsWebApiMixin__collectCrew (Runtime class dictionary)
- web.web_client_api.shop.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.ItemsWebApiMixin._ItemsWebApiMixin__collectGuiItems (Runtime class dictionary)
- web.web_client_api.shop.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.ItemsWebApiMixin._ItemsWebApiMixin__collectInstalledEnhancements (Runtime class dictionary)
- web.web_client_api.shop.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.ItemsWebApiMixin._ItemsWebApiMixin__collectInventoryEnhancements (Runtime class dictionary)
- web.web_client_api.shop.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.ItemsWebApiMixin._ItemsWebApiMixin__collectItems (Runtime class dictionary)
- web.web_client_api.shop.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.ItemsWebApiMixin._ItemsWebApiMixin__collectPremiumPacks (Runtime class dictionary)
- web.web_client_api.shop.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.ItemsWebApiMixin._ItemsWebApiMixin__getCompatVehicles (Runtime class dictionary)
- web.web_client_api.shop.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.ItemsWebApiMixin._ItemsWebApiMixin__getFittedVehicles (Runtime class dictionary)
- web.web_client_api.shop.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.ItemsWebApiMixin._ItemsWebApiMixin__getFormatter (Runtime class dictionary)
- web.web_client_api.shop.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.ItemsWebApiMixin._ItemsWebApiMixin__getItemByCD (Runtime class dictionary)
- web.web_client_api.shop.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.ItemsWebApiMixin._ItemsWebApiMixin__makeFormatterKey (Runtime class dictionary)
- web.web_client_api.shop.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.ItemsWebApiMixin.getItemByCD (Runtime class dictionary)
- web.web_client_api.shop.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.ItemsWebApiMixin.getItems (Runtime class dictionary)
- web.web_client_api.shop.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.ItemsWebApiMixin.getItemsByCD (Runtime class dictionary)
- web.web_client_api.shop.ItemsWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.RenewableSubWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.RenewableSubWebApiMixin.getSubscriptionInfo (Runtime class dictionary)
- web.web_client_api.shop.RenewableSubWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.RenewableSubWebApiMixin.handleSubscriptionInfoWindow (Runtime class dictionary)
- web.web_client_api.shop.RenewableSubWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.SettingsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.SettingsWebApiMixin.clear (Runtime class dictionary)
- web.web_client_api.shop.SettingsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.SettingsWebApiMixin.getSetting (Runtime class dictionary)
- web.web_client_api.shop.SettingsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.SettingsWebApiMixin.getSettings (Runtime class dictionary)
- web.web_client_api.shop.SettingsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.SettingsWebApiMixin.remove (Runtime class dictionary)
- web.web_client_api.shop.SettingsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.SettingsWebApiMixin.setSetting (Runtime class dictionary)
- web.web_client_api.shop.SettingsWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.ShopWebApi — DECLARES_METHOD → web.web_client_api.shop.ShopWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.shop.ShopWebApi — INHERITS → web.web_client_api.shop.actions.ActionsWebApiMixin (Runtime class __bases__)
- web.web_client_api.shop.ShopWebApi — INHERITS → web.web_client_api.shop.boosters.BoostersInfoWebApiMixin (Runtime class __bases__)
- web.web_client_api.shop.ShopWebApi — INHERITS → web.web_client_api.shop.common.SettingsWebApiMixin (Runtime class __bases__)
- web.web_client_api.shop.ShopWebApi — INHERITS → web.web_client_api.shop.renewable_subscription.RenewableSubWebApiMixin (Runtime class __bases__)
- web.web_client_api.shop.ShopWebApi — INHERITS → web.web_client_api.shop.stats.BalanceWebApiMixin (Runtime class __bases__)
- web.web_client_api.shop.ShopWebApi — INHERITS → web.web_client_api.shop.stock.ItemsWebApiMixin (Runtime class __bases__)
- web.web_client_api.shop.ShopWebApi — INHERITS → web.web_client_api.shop.telecom_rentals.TelecomRentalsWebApiMixin (Runtime class __bases__)
- web.web_client_api.shop.ShopWebApi — INHERITS → web.web_client_api.shop.trade.TradeWebApiMixin (Runtime class __bases__)
- web.web_client_api.shop.ShopWebApi — INHERITS → web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin (Runtime class __bases__)
- web.web_client_api.shop.TelecomRentalsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.TelecomRentalsWebApiMixin.getTelecomRentalsInfo (Runtime class dictionary)
- web.web_client_api.shop.TelecomRentalsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.TelecomRentalsWebApiMixin.telecomRentDelayed (Runtime class dictionary)
- web.web_client_api.shop.TelecomRentalsWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.TradeWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.TradeWebApiMixin._TradeWebApiMixin__makeResult (Runtime class dictionary)
- web.web_client_api.shop.TradeWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.TradeWebApiMixin.buyItems (Runtime class dictionary)
- web.web_client_api.shop.TradeWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.TradeWebApiMixin.exchange (Runtime class dictionary)
- web.web_client_api.shop.TradeWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.UnifiedTradeInWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.UnifiedTradeInWebApiMixin._getBuyVehicleFormatter (Runtime class dictionary)
- web.web_client_api.shop.UnifiedTradeInWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.UnifiedTradeInWebApiMixin._getSellVehicleFormatter (Runtime class dictionary)
- web.web_client_api.shop.UnifiedTradeInWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.UnifiedTradeInWebApiMixin.executeUnifiedTradeIn (Runtime class dictionary)
- web.web_client_api.shop.UnifiedTradeInWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.UnifiedTradeInWebApiMixin.getUnifiedTradeInEnabled (Runtime class dictionary)
- web.web_client_api.shop.UnifiedTradeInWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.UnifiedTradeInWebApiMixin.getUnifiedTradeInInfo (Runtime class dictionary)
- web.web_client_api.shop.UnifiedTradeInWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.UnifiedTradeInWebApiMixin.setUnifiedTradeInVehicleToBuy (Runtime class dictionary)
- web.web_client_api.shop.UnifiedTradeInWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.UnifiedTradeInWebApiMixin.setUnifiedTradeInVehicleToSell (Runtime class dictionary)
- web.web_client_api.shop.UnifiedTradeInWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop — IMPORTS → web.web_client_api.shop.actions (Runtime module namespace reference)
- web.web_client_api.shop — IMPORTS → web.web_client_api.shop.boosters (Runtime module namespace reference)
- web.web_client_api.shop — IMPORTS → web.web_client_api.shop.common (Runtime module namespace reference)
- web.web_client_api.shop — IMPORTS → web.web_client_api.shop.crew (Runtime module namespace reference)
- web.web_client_api.shop — IMPORTS → web.web_client_api.shop.formatters (Runtime module namespace reference)
- web.web_client_api.shop — IMPORTS → web.web_client_api.shop.renewable_subscription (Runtime module namespace reference)
- web.web_client_api.shop — IMPORTS → web.web_client_api.shop.stats (Runtime module namespace reference)
- web.web_client_api.shop — IMPORTS → web.web_client_api.shop.stock (Runtime module namespace reference)
- web.web_client_api.shop — IMPORTS → web.web_client_api.shop.telecom_rentals (Runtime module namespace reference)
- web.web_client_api.shop — IMPORTS → web.web_client_api.shop.trade (Runtime module namespace reference)
- web.web_client_api.shop — IMPORTS → web.web_client_api.shop.unified_trade_in (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:37Z | runtime_introspection | Read-only REPL inventory: 55 symbols and 72 relationships.
