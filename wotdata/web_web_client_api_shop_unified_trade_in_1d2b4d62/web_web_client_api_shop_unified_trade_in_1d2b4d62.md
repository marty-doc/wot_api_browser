# web.web_client_api.shop.unified_trade_in runtime API

- Module: web.web_client_api.shop.unified_trade_in
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:42Z
- Symbols: 333
- Resources: 0

## Runtime symbols

### web.web_client_api.shop.unified_trade_in

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "Field", 
    "FormatterField", 
    "IItemsCache", 
    "ITradeInController", 
    "TradeInFormatter", 
    "TradeInShopVehicleStates", 
    "UNDEFINED_ITEM_CD", 
    "UnifiedTradeInWebApiMixin", 
    "VIEW_ALIAS", 
    "Vehicle", 
    "W2CSchema", 
    "_SelectedVehicleSchema", 
    "absolute_import", 
    "dependency", 
    "formatters", 
    "shared_events", 
    "typing", 
    "viewvalues", 
    "w2c"
  ]
}

### web.web_client_api.shop.unified_trade_in.Field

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

### web.web_client_api.shop.unified_trade_in.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Field", 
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

### web.web_client_api.shop.unified_trade_in.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Field", 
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

### web.web_client_api.shop.unified_trade_in.FormatterField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Field(name, getter)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "getter", 
    "name"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### web.web_client_api.shop.unified_trade_in.FormatterField._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.FormatterField", 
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

### web.web_client_api.shop.unified_trade_in.FormatterField._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Field object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.FormatterField", 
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

### web.web_client_api.shop.unified_trade_in.FormatterField._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Field object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.FormatterField", 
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

### web.web_client_api.shop.unified_trade_in.FormatterField.getter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.FormatterField"
}

### web.web_client_api.shop.unified_trade_in.FormatterField.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.FormatterField"
}

### web.web_client_api.shop.unified_trade_in.IItemsCache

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

### web.web_client_api.shop.unified_trade_in.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.IItemsCache"
}

### web.web_client_api.shop.unified_trade_in.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.IItemsCache", 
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

### web.web_client_api.shop.unified_trade_in.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.IItemsCache", 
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

### web.web_client_api.shop.unified_trade_in.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.IItemsCache"
}

### web.web_client_api.shop.unified_trade_in.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.IItemsCache", 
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

### web.web_client_api.shop.unified_trade_in.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.IItemsCache", 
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

### web.web_client_api.shop.unified_trade_in.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.IItemsCache"
}

### web.web_client_api.shop.unified_trade_in.ITradeInController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "addTradeInPriceIfNeeded", 
    "getAllPossibleVehiclesToBuy", 
    "getAllPossibleVehiclesToSell", 
    "getConfig", 
    "getExpirationTime", 
    "getPossibleVehiclesToBuy", 
    "getSelectedVehicleToBuy", 
    "getSelectedVehicleToSell", 
    "getTradeInDiscounts", 
    "getTradeInPrice", 
    "getVehiclesToBuy", 
    "getVehiclesToSell", 
    "hasAvailableOffer", 
    "isEnabled", 
    "selectVehicleToBuy", 
    "selectVehicleToSell", 
    "validatePossibleVehicleToBuy"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### web.web_client_api.shop.unified_trade_in.ITradeInController.addTradeInPriceIfNeeded

- Kind: method
- Signature: (self, vehicle, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "money"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.ITradeInController.getAllPossibleVehiclesToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1041, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.ITradeInController.getAllPossibleVehiclesToSell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.ITradeInController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.ITradeInController.getExpirationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.ITradeInController.getPossibleVehiclesToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1044, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.ITradeInController.getSelectedVehicleToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.ITradeInController.getSelectedVehicleToSell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1066, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.ITradeInController.getTradeInDiscounts

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1099, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.ITradeInController.getTradeInPrice

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.ITradeInController.getVehiclesToBuy

- Kind: method
- Signature: (self, respectSelectedVehicleToSell)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respectSelectedVehicleToSell"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.ITradeInController.getVehiclesToSell

- Kind: method
- Signature: (self, respectSelectedVehicleToBuy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respectSelectedVehicleToBuy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1090, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.ITradeInController.hasAvailableOffer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1080, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.ITradeInController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.ITradeInController.selectVehicleToBuy

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1047, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.ITradeInController.selectVehicleToSell

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1058, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.ITradeInController.validatePossibleVehicleToBuy

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.TradeInFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.unified_trade_in.TradeInFormatter.format

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.TradeInFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/unified_trade_in.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.TradeInShopVehicleStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DAMAGED", 
    "IN_BATTLE", 
    "IN_TACTICAL_UNIT", 
    "OK", 
    "UNSUITABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.unified_trade_in.UNDEFINED_ITEM_CD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin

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

### web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin._getBuyVehicleFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin", 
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

### web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin._getSellVehicleFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin", 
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

### web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin.executeUnifiedTradeIn

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin", 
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

### web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin.getUnifiedTradeInEnabled

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin", 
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

### web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin.getUnifiedTradeInInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin", 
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

### web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin.setUnifiedTradeInVehicleToBuy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin", 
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

### web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin.setUnifiedTradeInVehicleToSell

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin", 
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

### web.web_client_api.shop.unified_trade_in.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### web.web_client_api.shop.unified_trade_in.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 340, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "layoutList", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrnentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "otherVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId", 
      "regionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "proxy", 
      "itemTypes", 
      "season", 
      "itemFilter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "defRoleLevel", 
      "skillsByIdxs", 
      "levelByIdxs", 
      "nativeVehsByIdxs", 
      "activateBrotherhood", 
      "skillLevelsByIdxs", 
      "skillsEfficiencyByIdxs", 
      "rolesBonusSkills", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "False", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "withOverrides"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleId", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "8"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "customState", 
      "ignoreDisabled", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "postProgressionItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setupIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkForRent"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "externalState"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "season", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.unified_trade_in.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.W2CSchema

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

### web.web_client_api.shop.unified_trade_in._SelectedVehicleSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "vehicleCompactDescriptor"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.shop.unified_trade_in.viewvalues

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
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### web.web_client_api.shop.unified_trade_in.w2c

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

- web.web_client_api.shop.unified_trade_in.Field — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Field.hasType (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Field — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.unified_trade_in.FormatterField — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.FormatterField._asdict (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.FormatterField — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.FormatterField._make (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.FormatterField — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.FormatterField._replace (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.FormatterField — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.FormatterField.getter (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.FormatterField — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.FormatterField.name (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.FormatterField — INHERITS → __builtin__.tuple (Runtime class __bases__)
- web.web_client_api.shop.unified_trade_in.IItemsCache — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.IItemsCache — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.IItemsCache — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.IItemsCache — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.IItemsCache — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.IItemsCache — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.IItemsCache — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.ITradeInController.addTradeInPriceIfNeeded (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.ITradeInController.getAllPossibleVehiclesToBuy (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.ITradeInController.getAllPossibleVehiclesToSell (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.ITradeInController.getConfig (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.ITradeInController.getExpirationTime (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.ITradeInController.getPossibleVehiclesToBuy (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.ITradeInController.getSelectedVehicleToBuy (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.ITradeInController.getSelectedVehicleToSell (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.ITradeInController.getTradeInDiscounts (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.ITradeInController.getTradeInPrice (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.ITradeInController.getVehiclesToBuy (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.ITradeInController.getVehiclesToSell (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.ITradeInController.hasAvailableOffer (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.ITradeInController.isEnabled (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.ITradeInController.selectVehicleToBuy (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.ITradeInController.selectVehicleToSell (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.ITradeInController.validatePossibleVehicleToBuy (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.shop.unified_trade_in.TradeInFormatter — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.TradeInFormatter.format (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.TradeInFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.unified_trade_in.TradeInShopVehicleStates — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin._getBuyVehicleFormatter (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin._getSellVehicleFormatter (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin.executeUnifiedTradeIn (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin.getUnifiedTradeInEnabled (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin.getUnifiedTradeInInfo (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin.setUnifiedTradeInVehicleToBuy (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin.setUnifiedTradeInVehicleToSell (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.unified_trade_in.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__createModules (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle._buildCrew (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle._calcSellPrice (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle._compare (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle._getDescriptor (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle._getShortInfo (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle._mayPurchase (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle._parseCompDescr (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle._parserOptDevs (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle._sortByType (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.calcCrewBonuses (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.checkUndamagedState (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.clearCustomState (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.clearPostProgression (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.copyCrew (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.createAppliedOutfits (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getAnchors (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getBonusCamo (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getCrewWithSkills (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getCustomState (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getDisclaimerTag (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getExtraIconInfo (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getGUIEmblemID (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getMechanics (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getNewC11nItems (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getOutfit (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getOutfitComponent (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getPerfectCrew (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getRentPackage (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getShopIcon (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getSimilarCrew (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getState (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getUnlocksDescr (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.hasBonusCamo (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.hasDisclaimer (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.hasLimitedRestore (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.hasLockMode (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.hasOutfit (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.hasStyle (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.initCrew (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.installPostProgression (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.installPostProgressionItem (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.isAutoEquipFull (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.isAutoLoadFull (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.isCustomStateSet (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.isGroupReady (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.isPreviewAllowed (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.isRecentlyRestored (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.isRestoreAvailable (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.isRestorePossible (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.isRoleSlotExists (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.isRotationApplied (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.mayPurchase (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.mayRent (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.mayRestore (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.postProgressionAvailability (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.setCustomOutfit (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.setCustomState (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_METHOD → web.web_client_api.shop.unified_trade_in.Vehicle.setOutfits (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.activeInNationGroup (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.ammoMaxSize (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.ammoMinSize (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.battleAbilities (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.battleBoosters (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.bonuses (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.buyPrices (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.canNotBeSold (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.canSell (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.canTradeIn (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.canTradeOff (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.chassis (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.clanLock (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.compactDescr (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.consumables (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.crew (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.crewIndices (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.currentSeasonRent (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.dailyXPFactor (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.discountPercentage (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.engine (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.fuelTank (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.fullDescription (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.groupIDs (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.gun (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.hasBattleTurrets (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.hasConsumables (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.hasCrew (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.hasModulesToSelect (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.hasNationGroup (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.hasOptionalDevices (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.hasRentPackages (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.hasShells (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.hasTurrets (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.health (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.icon (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.iconContour (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.iconSmall (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.iconUnique (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.iconUniqueLight (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.invID (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isAlive (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isAmmoEmpty (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isAmmoFull (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isAutoEquip (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isAutoLoad (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isAutoRentStyle (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isAutoRepair (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isAutoReturn (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isAwaitingBattle (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isBroken (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isCollectible (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isCrewFull (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isCrewHidden (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isCrewLocked (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isDisabled (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isDisabledForBuy (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isEarnCrystals (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isElite (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isEquipmentLocked (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isEvent (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isExternalRent (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isFavorite (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isFreeExchange (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isFreeXpReserve (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isFullyElite (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isInBattle (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isInPrebattle (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isInUnit (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isLocked (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isModeHidden (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isObserver (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isOutfitLocked (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isPostProgressionActive (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isPostProgressionExists (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isPremium (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isPremiumIGR (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isPurchased (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isReadyToFight (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isRentAvailable (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isRentPromotion (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isRentable (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isRented (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isRoleSlotActive (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isScout (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isSeasonRent (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isSecret (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isSelected (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isSpecial (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isStorageHidden (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isTelecom (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isTelecomDealOver (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isTelecomRent (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isTradeInAvailable (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isUnique (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isUnrecoverable (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isWheeledTech (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isWotPlus (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.isXPToTman (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.lastCrew (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.level (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.lock (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.longUserName (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.maxRentDuration (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.minRentDuration (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.minRentPrice (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.miscAttrs (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.modelState (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.modules (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.name (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.optDevices (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.outfits (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.postProgression (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.radio (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.rentCompensation (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.rentExpiryState (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.rentExpiryTime (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.rentLeftBattles (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.rentLeftTime (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.rentLeftWins (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.rentPackages (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.rentalIsActive (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.rentalIsOver (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.repairCost (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.restorePrice (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.role (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.roleActions (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.roleActionsLabels (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.roleLabel (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.rotationGroupIdx (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.rotationGroupNum (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.searchableShortUserName (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.searchableUserName (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.settings (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.setupLayouts (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.shells (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.shortUserName (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.tags (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.tradeOffPrice (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.turret (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.type (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.typeBigIconResource (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.typeDescr (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.typeOfLockingArena (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.typeUserName (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.unlockedBy (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.userName (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.unified_trade_in.Vehicle.xp (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- web.web_client_api.shop.unified_trade_in.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.shop.unified_trade_in._SelectedVehicleSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.shop.unified_trade_in — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- web.web_client_api.shop.unified_trade_in — IMPORTS → helpers.dependency (Runtime module namespace reference)
- web.web_client_api.shop.unified_trade_in — IMPORTS → typing (Runtime module namespace reference)
- web.web_client_api.shop.unified_trade_in — IMPORTS → web.web_client_api.shop.formatters (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:42Z | runtime_introspection | Read-only REPL inventory: 333 symbols and 333 relationships.
