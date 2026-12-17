# web.client_web_api.shop.unified_trade_in runtime API

- Module: web.client_web_api.shop.unified_trade_in
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:26Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### web.client_web_api.shop.unified_trade_in

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "C2WHandler", 
    "EventSystemEntity", 
    "ITradeInController", 
    "UnifiedTradeInEventHandler", 
    "absolute_import", 
    "c2w", 
    "dependency", 
    "events", 
    "g_clientUpdateManager"
  ]
}

### web.client_web_api.shop.unified_trade_in.C2WHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_C2WHandler__cachePrevious", 
    "_C2WHandler__hashedEvent", 
    "_C2WHandler__isDuplicate", 
    "_sendWebEvent", 
    "fini", 
    "init", 
    "preventIdentical"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.client_web_api.shop.unified_trade_in.C2WHandler._C2WHandler__cachePrevious

- Kind: method
- Signature: (self, eTime, eType, eData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.C2WHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eTime", 
      "eType", 
      "eData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.shop.unified_trade_in.C2WHandler._C2WHandler__hashedEvent

- Kind: method
- Signature: (webEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.C2WHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "webEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.shop.unified_trade_in.C2WHandler._C2WHandler__isDuplicate

- Kind: method
- Signature: (self, eTime, eType, eData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.C2WHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eTime", 
      "eType", 
      "eData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.shop.unified_trade_in.C2WHandler._sendWebEvent

- Kind: method
- Signature: (self, webEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.C2WHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "webEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.shop.unified_trade_in.C2WHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.C2WHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.shop.unified_trade_in.C2WHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.C2WHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.shop.unified_trade_in.C2WHandler.preventIdentical

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.shop.unified_trade_in.C2WHandler"
}

### web.client_web_api.shop.unified_trade_in.EventSystemEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addListener", 
    "addRestriction", 
    "fireEvent", 
    "removeListener", 
    "removeRestriction"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity"
  ]
}

### web.client_web_api.shop.unified_trade_in.EventSystemEntity.addListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.EventSystemEntity", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "eventType", 
      "handler", 
      "scope", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "1"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.shop.unified_trade_in.EventSystemEntity.addRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.EventSystemEntity", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "eventType", 
      "restriction", 
      "scope", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "1"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.shop.unified_trade_in.EventSystemEntity.fireEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.EventSystemEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.shop.unified_trade_in.EventSystemEntity.removeListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.EventSystemEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventType", 
      "handler", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.shop.unified_trade_in.EventSystemEntity.removeRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.EventSystemEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventType", 
      "restriction", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.shop.unified_trade_in.ITradeInController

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

### web.client_web_api.shop.unified_trade_in.ITradeInController.addTradeInPriceIfNeeded

- Kind: method
- Signature: (self, vehicle, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.ITradeInController", 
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

### web.client_web_api.shop.unified_trade_in.ITradeInController.getAllPossibleVehiclesToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.ITradeInController", 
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

### web.client_web_api.shop.unified_trade_in.ITradeInController.getAllPossibleVehiclesToSell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.ITradeInController", 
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

### web.client_web_api.shop.unified_trade_in.ITradeInController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.ITradeInController", 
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

### web.client_web_api.shop.unified_trade_in.ITradeInController.getExpirationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.ITradeInController", 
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

### web.client_web_api.shop.unified_trade_in.ITradeInController.getPossibleVehiclesToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.ITradeInController", 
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

### web.client_web_api.shop.unified_trade_in.ITradeInController.getSelectedVehicleToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.ITradeInController", 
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

### web.client_web_api.shop.unified_trade_in.ITradeInController.getSelectedVehicleToSell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.ITradeInController", 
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

### web.client_web_api.shop.unified_trade_in.ITradeInController.getTradeInDiscounts

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.ITradeInController", 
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

### web.client_web_api.shop.unified_trade_in.ITradeInController.getTradeInPrice

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.ITradeInController", 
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

### web.client_web_api.shop.unified_trade_in.ITradeInController.getVehiclesToBuy

- Kind: method
- Signature: (self, respectSelectedVehicleToSell)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.ITradeInController", 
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

### web.client_web_api.shop.unified_trade_in.ITradeInController.getVehiclesToSell

- Kind: method
- Signature: (self, respectSelectedVehicleToBuy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.ITradeInController", 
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

### web.client_web_api.shop.unified_trade_in.ITradeInController.hasAvailableOffer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.ITradeInController", 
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

### web.client_web_api.shop.unified_trade_in.ITradeInController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.ITradeInController", 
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

### web.client_web_api.shop.unified_trade_in.ITradeInController.selectVehicleToBuy

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.ITradeInController", 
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

### web.client_web_api.shop.unified_trade_in.ITradeInController.selectVehicleToSell

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.ITradeInController", 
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

### web.client_web_api.shop.unified_trade_in.ITradeInController.validatePossibleVehicleToBuy

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.ITradeInController", 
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

### web.client_web_api.shop.unified_trade_in.UnifiedTradeInEventHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_UnifiedTradeInEventHandler__onTokensUpdate", 
    "_UnifiedTradeInEventHandler__onTradeInDataChanged", 
    "_UnifiedTradeInEventHandler__tradeIn", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler", 
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

### web.client_web_api.shop.unified_trade_in.UnifiedTradeInEventHandler._UnifiedTradeInEventHandler__onTokensUpdate

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.UnifiedTradeInEventHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/shop/unified_trade_in.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.shop.unified_trade_in.UnifiedTradeInEventHandler._UnifiedTradeInEventHandler__onTradeInDataChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.UnifiedTradeInEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.client_web_api.shop.unified_trade_in.UnifiedTradeInEventHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.UnifiedTradeInEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/shop/unified_trade_in.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.shop.unified_trade_in.UnifiedTradeInEventHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.unified_trade_in.UnifiedTradeInEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/shop/unified_trade_in.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.shop.unified_trade_in.c2w

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "preventIdentical"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.shop.unified_trade_in.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- web.client_web_api.shop.unified_trade_in.C2WHandler — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.C2WHandler._C2WHandler__cachePrevious (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.C2WHandler — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.C2WHandler._C2WHandler__hashedEvent (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.C2WHandler — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.C2WHandler._C2WHandler__isDuplicate (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.C2WHandler — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.C2WHandler._sendWebEvent (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.C2WHandler — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.C2WHandler.fini (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.C2WHandler — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.C2WHandler.init (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.C2WHandler — DECLARES_PROPERTY → web.client_web_api.shop.unified_trade_in.C2WHandler.preventIdentical (Runtime property descriptor)
- web.client_web_api.shop.unified_trade_in.C2WHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- web.client_web_api.shop.unified_trade_in.EventSystemEntity — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.EventSystemEntity.addListener (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.EventSystemEntity — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.EventSystemEntity.addRestriction (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.EventSystemEntity — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.EventSystemEntity.fireEvent (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.EventSystemEntity — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.EventSystemEntity.removeListener (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.EventSystemEntity — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.EventSystemEntity.removeRestriction (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.EventSystemEntity — INHERITS → gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity (Runtime class __bases__)
- web.client_web_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.ITradeInController.addTradeInPriceIfNeeded (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.ITradeInController.getAllPossibleVehiclesToBuy (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.ITradeInController.getAllPossibleVehiclesToSell (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.ITradeInController.getConfig (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.ITradeInController.getExpirationTime (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.ITradeInController.getPossibleVehiclesToBuy (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.ITradeInController.getSelectedVehicleToBuy (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.ITradeInController.getSelectedVehicleToSell (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.ITradeInController.getTradeInDiscounts (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.ITradeInController.getTradeInPrice (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.ITradeInController.getVehiclesToBuy (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.ITradeInController.getVehiclesToSell (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.ITradeInController.hasAvailableOffer (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.ITradeInController.isEnabled (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.ITradeInController.selectVehicleToBuy (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.ITradeInController.selectVehicleToSell (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.ITradeInController — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.ITradeInController.validatePossibleVehicleToBuy (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.ITradeInController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.client_web_api.shop.unified_trade_in.UnifiedTradeInEventHandler — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.UnifiedTradeInEventHandler._UnifiedTradeInEventHandler__onTokensUpdate (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.UnifiedTradeInEventHandler — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.UnifiedTradeInEventHandler._UnifiedTradeInEventHandler__onTradeInDataChanged (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.UnifiedTradeInEventHandler — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.UnifiedTradeInEventHandler.fini (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.UnifiedTradeInEventHandler — DECLARES_METHOD → web.client_web_api.shop.unified_trade_in.UnifiedTradeInEventHandler.init (Runtime class dictionary)
- web.client_web_api.shop.unified_trade_in.UnifiedTradeInEventHandler — INHERITS → gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- web.client_web_api.shop.unified_trade_in.UnifiedTradeInEventHandler — INHERITS → web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.shop.unified_trade_in — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- web.client_web_api.shop.unified_trade_in — IMPORTS → gui.shared.events (Runtime module namespace reference)
- web.client_web_api.shop.unified_trade_in — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:26Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 41 relationships.
