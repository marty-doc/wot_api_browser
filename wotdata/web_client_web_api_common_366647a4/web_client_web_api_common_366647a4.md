# web.client_web_api.common runtime API

- Module: web.client_web_api.common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:23Z
- Symbols: 67
- Resources: 0

## Runtime symbols

### web.client_web_api.common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BalanceEventHandler", 
    "BattlePassEventHandler", 
    "BrowsersBridgeC2W", 
    "Event", 
    "PersonalExchangeRatesDiscountsEventHandler", 
    "PlatformEventHandler", 
    "RankedEventHandler", 
    "ReactiveCommunicationEventHandler", 
    "SeniorityAwardsEventHandler", 
    "TelecomTokenEventHandler", 
    "UnifiedTradeInEventHandler", 
    "VehicleCompareEventHandler", 
    "VehicleStateEventHandler", 
    "WebEventSender", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

### web.client_web_api.common.BalanceEventHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BalanceEventHandler__itemsCache", 
    "_BalanceEventHandler__onBalanceUpdate", 
    "_BalanceEventHandler__onWalletUpdate", 
    "_BalanceEventHandler__walletController", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

### web.client_web_api.common.BalanceEventHandler._BalanceEventHandler__onBalanceUpdate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.BalanceEventHandler", 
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

### web.client_web_api.common.BalanceEventHandler._BalanceEventHandler__onWalletUpdate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.BalanceEventHandler", 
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

### web.client_web_api.common.BalanceEventHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.BalanceEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/shop/stats.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.BalanceEventHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.BalanceEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/shop/stats.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.BattlePassEventHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BattlePassEventHandler__battlePass", 
    "_BattlePassEventHandler__sendInfo", 
    "_getEvents", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler", 
    "helpers.events_handler.EventsHandler"
  ]
}

### web.client_web_api.common.BattlePassEventHandler._BattlePassEventHandler__sendInfo

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.BattlePassEventHandler", 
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

### web.client_web_api.common.BattlePassEventHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.BattlePassEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/battle_pass/__init__.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.BattlePassEventHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.BattlePassEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/battle_pass/__init__.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.BattlePassEventHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.BattlePassEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/battle_pass/__init__.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.BrowsersBridgeC2W

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_BrowsersBridgeC2W__handleProxyData", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

### web.client_web_api.common.BrowsersBridgeC2W._BrowsersBridgeC2W__handleProxyData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.BrowsersBridgeC2W", 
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

### web.client_web_api.common.BrowsersBridgeC2W.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.BrowsersBridgeC2W", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/ranked/__init__.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.BrowsersBridgeC2W.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.BrowsersBridgeC2W", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/ranked/__init__.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### web.client_web_api.common.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.PersonalExchangeRatesDiscountsEventHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_PersonalExchangeRatesDiscountsEventHandler__exchangeRatesProvider", 
    "_PersonalExchangeRatesDiscountsEventHandler__sendNotify", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

### web.client_web_api.common.PersonalExchangeRatesDiscountsEventHandler._PersonalExchangeRatesDiscountsEventHandler__sendNotify

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.PersonalExchangeRatesDiscountsEventHandler", 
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

### web.client_web_api.common.PersonalExchangeRatesDiscountsEventHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.PersonalExchangeRatesDiscountsEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/exchange/__init__.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.PersonalExchangeRatesDiscountsEventHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.PersonalExchangeRatesDiscountsEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/exchange/__init__.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.PlatformEventHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_PlatformEventHandler__onOverlay", 
    "_PlatformEventHandler__onPayment", 
    "_PlatformEventHandler__platform", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

### web.client_web_api.common.PlatformEventHandler._PlatformEventHandler__onOverlay

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.PlatformEventHandler", 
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

### web.client_web_api.common.PlatformEventHandler._PlatformEventHandler__onPayment

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.PlatformEventHandler", 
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

### web.client_web_api.common.PlatformEventHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.PlatformEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/platform/__init__.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.PlatformEventHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.PlatformEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/platform/__init__.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.RankedEventHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_RankedEventHandler__onTokensUpdate", 
    "_RankedEventHandler__sendTokens", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

### web.client_web_api.common.RankedEventHandler._RankedEventHandler__onTokensUpdate

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.RankedEventHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/ranked/__init__.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.RankedEventHandler._RankedEventHandler__sendTokens

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.RankedEventHandler", 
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

### web.client_web_api.common.RankedEventHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.RankedEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/ranked/__init__.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.RankedEventHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.RankedEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/ranked/__init__.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.ReactiveCommunicationEventHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ReactiveCommunicationEventHandler__onChannelMessage", 
    "_ReactiveCommunicationEventHandler__onSubscriptionClosed", 
    "_ReactiveCommunicationEventHandler__service", 
    "fini", 
    "init", 
    "preventIdentical"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

### web.client_web_api.common.ReactiveCommunicationEventHandler._ReactiveCommunicationEventHandler__onChannelMessage

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.ReactiveCommunicationEventHandler", 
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

### web.client_web_api.common.ReactiveCommunicationEventHandler._ReactiveCommunicationEventHandler__onSubscriptionClosed

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.ReactiveCommunicationEventHandler", 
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

### web.client_web_api.common.ReactiveCommunicationEventHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.ReactiveCommunicationEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/reactive_comm/__init__.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.ReactiveCommunicationEventHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.ReactiveCommunicationEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/reactive_comm/__init__.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.ReactiveCommunicationEventHandler.preventIdentical

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.common.ReactiveCommunicationEventHandler"
}

### web.client_web_api.common.SeniorityAwardsEventHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SeniorityAwardsEventHandler__seniorityAwardsCtrl", 
    "_SeniorityAwardsEventHandler__seniorityAwardsVehicleSelectionUpdated", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

### web.client_web_api.common.SeniorityAwardsEventHandler._SeniorityAwardsEventHandler__seniorityAwardsVehicleSelectionUpdated

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.SeniorityAwardsEventHandler", 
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

### web.client_web_api.common.SeniorityAwardsEventHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.SeniorityAwardsEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/seniority_awards/__init__.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.SeniorityAwardsEventHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.SeniorityAwardsEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/seniority_awards/__init__.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.TelecomTokenEventHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_TelecomTokenEventHandler__onServerSettingChanged", 
    "_TelecomTokenEventHandler__onTokensUpdate", 
    "_TelecomTokenEventHandler__sendNotify", 
    "_lobbyContext", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

### web.client_web_api.common.TelecomTokenEventHandler._TelecomTokenEventHandler__onServerSettingChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.TelecomTokenEventHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/shop/telecom_rentals.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.TelecomTokenEventHandler._TelecomTokenEventHandler__onTokensUpdate

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.TelecomTokenEventHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/shop/telecom_rentals.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.TelecomTokenEventHandler._TelecomTokenEventHandler__sendNotify

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.TelecomTokenEventHandler", 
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

### web.client_web_api.common.TelecomTokenEventHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.TelecomTokenEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/shop/telecom_rentals.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.TelecomTokenEventHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.TelecomTokenEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/shop/telecom_rentals.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.UnifiedTradeInEventHandler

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

### web.client_web_api.common.UnifiedTradeInEventHandler._UnifiedTradeInEventHandler__onTokensUpdate

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.UnifiedTradeInEventHandler", 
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

### web.client_web_api.common.UnifiedTradeInEventHandler._UnifiedTradeInEventHandler__onTradeInDataChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.UnifiedTradeInEventHandler", 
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

### web.client_web_api.common.UnifiedTradeInEventHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.UnifiedTradeInEventHandler", 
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

### web.client_web_api.common.UnifiedTradeInEventHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.UnifiedTradeInEventHandler", 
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

### web.client_web_api.common.VehicleCompareEventHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_VehicleCompareEventHandler__comparisonBasket", 
    "_VehicleCompareEventHandler__onComparisonBasketChange", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

### web.client_web_api.common.VehicleCompareEventHandler._VehicleCompareEventHandler__onComparisonBasketChange

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.VehicleCompareEventHandler", 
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

### web.client_web_api.common.VehicleCompareEventHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.VehicleCompareEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/util/vehicle.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.VehicleCompareEventHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.VehicleCompareEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/util/vehicle.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.VehicleStateEventHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_VehicleStateEventHandler__itemsCache", 
    "_VehicleStateEventHandler__onVehicleStateChanged", 
    "_VehicleStateEventHandler__sendVehicleState", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

### web.client_web_api.common.VehicleStateEventHandler._VehicleStateEventHandler__onVehicleStateChanged

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.VehicleStateEventHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/util/vehicle.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.VehicleStateEventHandler._VehicleStateEventHandler__sendVehicleState

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.VehicleStateEventHandler", 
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

### web.client_web_api.common.VehicleStateEventHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.VehicleStateEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/util/vehicle.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.VehicleStateEventHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.VehicleStateEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/util/vehicle.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.WebEventSender

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_createHandlers", 
    "fini", 
    "init", 
    "sendEvent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.client_web_api.common.WebEventSender._createHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.WebEventSender", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/common.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.WebEventSender.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.WebEventSender", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/common.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.WebEventSender.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.WebEventSender", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/common.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common.WebEventSender.sendEvent

- Kind: method
- Signature: (self, webEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.common.WebEventSender", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "webEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/common.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.common._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- web.client_web_api.common.BalanceEventHandler — DECLARES_METHOD → web.client_web_api.common.BalanceEventHandler._BalanceEventHandler__onBalanceUpdate (Runtime class dictionary)
- web.client_web_api.common.BalanceEventHandler — DECLARES_METHOD → web.client_web_api.common.BalanceEventHandler._BalanceEventHandler__onWalletUpdate (Runtime class dictionary)
- web.client_web_api.common.BalanceEventHandler — DECLARES_METHOD → web.client_web_api.common.BalanceEventHandler.fini (Runtime class dictionary)
- web.client_web_api.common.BalanceEventHandler — DECLARES_METHOD → web.client_web_api.common.BalanceEventHandler.init (Runtime class dictionary)
- web.client_web_api.common.BalanceEventHandler — INHERITS → web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.common.BattlePassEventHandler — DECLARES_METHOD → web.client_web_api.common.BattlePassEventHandler._BattlePassEventHandler__sendInfo (Runtime class dictionary)
- web.client_web_api.common.BattlePassEventHandler — DECLARES_METHOD → web.client_web_api.common.BattlePassEventHandler._getEvents (Runtime class dictionary)
- web.client_web_api.common.BattlePassEventHandler — DECLARES_METHOD → web.client_web_api.common.BattlePassEventHandler.fini (Runtime class dictionary)
- web.client_web_api.common.BattlePassEventHandler — DECLARES_METHOD → web.client_web_api.common.BattlePassEventHandler.init (Runtime class dictionary)
- web.client_web_api.common.BattlePassEventHandler — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- web.client_web_api.common.BattlePassEventHandler — INHERITS → web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.common.BrowsersBridgeC2W — DECLARES_METHOD → web.client_web_api.common.BrowsersBridgeC2W._BrowsersBridgeC2W__handleProxyData (Runtime class dictionary)
- web.client_web_api.common.BrowsersBridgeC2W — DECLARES_METHOD → web.client_web_api.common.BrowsersBridgeC2W.fini (Runtime class dictionary)
- web.client_web_api.common.BrowsersBridgeC2W — DECLARES_METHOD → web.client_web_api.common.BrowsersBridgeC2W.init (Runtime class dictionary)
- web.client_web_api.common.BrowsersBridgeC2W — INHERITS → web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.common.Event — DECLARES_METHOD → web.client_web_api.common.Event.clear (Runtime class dictionary)
- web.client_web_api.common.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- web.client_web_api.common.PersonalExchangeRatesDiscountsEventHandler — DECLARES_METHOD → web.client_web_api.common.PersonalExchangeRatesDiscountsEventHandler._PersonalExchangeRatesDiscountsEventHandler__sendNotify (Runtime class dictionary)
- web.client_web_api.common.PersonalExchangeRatesDiscountsEventHandler — DECLARES_METHOD → web.client_web_api.common.PersonalExchangeRatesDiscountsEventHandler.fini (Runtime class dictionary)
- web.client_web_api.common.PersonalExchangeRatesDiscountsEventHandler — DECLARES_METHOD → web.client_web_api.common.PersonalExchangeRatesDiscountsEventHandler.init (Runtime class dictionary)
- web.client_web_api.common.PersonalExchangeRatesDiscountsEventHandler — INHERITS → web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.common.PlatformEventHandler — DECLARES_METHOD → web.client_web_api.common.PlatformEventHandler._PlatformEventHandler__onOverlay (Runtime class dictionary)
- web.client_web_api.common.PlatformEventHandler — DECLARES_METHOD → web.client_web_api.common.PlatformEventHandler._PlatformEventHandler__onPayment (Runtime class dictionary)
- web.client_web_api.common.PlatformEventHandler — DECLARES_METHOD → web.client_web_api.common.PlatformEventHandler.fini (Runtime class dictionary)
- web.client_web_api.common.PlatformEventHandler — DECLARES_METHOD → web.client_web_api.common.PlatformEventHandler.init (Runtime class dictionary)
- web.client_web_api.common.PlatformEventHandler — INHERITS → web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.common.RankedEventHandler — DECLARES_METHOD → web.client_web_api.common.RankedEventHandler._RankedEventHandler__onTokensUpdate (Runtime class dictionary)
- web.client_web_api.common.RankedEventHandler — DECLARES_METHOD → web.client_web_api.common.RankedEventHandler._RankedEventHandler__sendTokens (Runtime class dictionary)
- web.client_web_api.common.RankedEventHandler — DECLARES_METHOD → web.client_web_api.common.RankedEventHandler.fini (Runtime class dictionary)
- web.client_web_api.common.RankedEventHandler — DECLARES_METHOD → web.client_web_api.common.RankedEventHandler.init (Runtime class dictionary)
- web.client_web_api.common.RankedEventHandler — INHERITS → web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.common.ReactiveCommunicationEventHandler — DECLARES_METHOD → web.client_web_api.common.ReactiveCommunicationEventHandler._ReactiveCommunicationEventHandler__onChannelMessage (Runtime class dictionary)
- web.client_web_api.common.ReactiveCommunicationEventHandler — DECLARES_METHOD → web.client_web_api.common.ReactiveCommunicationEventHandler._ReactiveCommunicationEventHandler__onSubscriptionClosed (Runtime class dictionary)
- web.client_web_api.common.ReactiveCommunicationEventHandler — DECLARES_METHOD → web.client_web_api.common.ReactiveCommunicationEventHandler.fini (Runtime class dictionary)
- web.client_web_api.common.ReactiveCommunicationEventHandler — DECLARES_METHOD → web.client_web_api.common.ReactiveCommunicationEventHandler.init (Runtime class dictionary)
- web.client_web_api.common.ReactiveCommunicationEventHandler — DECLARES_PROPERTY → web.client_web_api.common.ReactiveCommunicationEventHandler.preventIdentical (Runtime property descriptor)
- web.client_web_api.common.ReactiveCommunicationEventHandler — INHERITS → web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.common.SeniorityAwardsEventHandler — DECLARES_METHOD → web.client_web_api.common.SeniorityAwardsEventHandler._SeniorityAwardsEventHandler__seniorityAwardsVehicleSelectionUpdated (Runtime class dictionary)
- web.client_web_api.common.SeniorityAwardsEventHandler — DECLARES_METHOD → web.client_web_api.common.SeniorityAwardsEventHandler.fini (Runtime class dictionary)
- web.client_web_api.common.SeniorityAwardsEventHandler — DECLARES_METHOD → web.client_web_api.common.SeniorityAwardsEventHandler.init (Runtime class dictionary)
- web.client_web_api.common.SeniorityAwardsEventHandler — INHERITS → web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.common.TelecomTokenEventHandler — DECLARES_METHOD → web.client_web_api.common.TelecomTokenEventHandler._TelecomTokenEventHandler__onServerSettingChanged (Runtime class dictionary)
- web.client_web_api.common.TelecomTokenEventHandler — DECLARES_METHOD → web.client_web_api.common.TelecomTokenEventHandler._TelecomTokenEventHandler__onTokensUpdate (Runtime class dictionary)
- web.client_web_api.common.TelecomTokenEventHandler — DECLARES_METHOD → web.client_web_api.common.TelecomTokenEventHandler._TelecomTokenEventHandler__sendNotify (Runtime class dictionary)
- web.client_web_api.common.TelecomTokenEventHandler — DECLARES_METHOD → web.client_web_api.common.TelecomTokenEventHandler.fini (Runtime class dictionary)
- web.client_web_api.common.TelecomTokenEventHandler — DECLARES_METHOD → web.client_web_api.common.TelecomTokenEventHandler.init (Runtime class dictionary)
- web.client_web_api.common.TelecomTokenEventHandler — INHERITS → web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.common.UnifiedTradeInEventHandler — DECLARES_METHOD → web.client_web_api.common.UnifiedTradeInEventHandler._UnifiedTradeInEventHandler__onTokensUpdate (Runtime class dictionary)
- web.client_web_api.common.UnifiedTradeInEventHandler — DECLARES_METHOD → web.client_web_api.common.UnifiedTradeInEventHandler._UnifiedTradeInEventHandler__onTradeInDataChanged (Runtime class dictionary)
- web.client_web_api.common.UnifiedTradeInEventHandler — DECLARES_METHOD → web.client_web_api.common.UnifiedTradeInEventHandler.fini (Runtime class dictionary)
- web.client_web_api.common.UnifiedTradeInEventHandler — DECLARES_METHOD → web.client_web_api.common.UnifiedTradeInEventHandler.init (Runtime class dictionary)
- web.client_web_api.common.UnifiedTradeInEventHandler — INHERITS → gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- web.client_web_api.common.UnifiedTradeInEventHandler — INHERITS → web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.common.VehicleCompareEventHandler — DECLARES_METHOD → web.client_web_api.common.VehicleCompareEventHandler._VehicleCompareEventHandler__onComparisonBasketChange (Runtime class dictionary)
- web.client_web_api.common.VehicleCompareEventHandler — DECLARES_METHOD → web.client_web_api.common.VehicleCompareEventHandler.fini (Runtime class dictionary)
- web.client_web_api.common.VehicleCompareEventHandler — DECLARES_METHOD → web.client_web_api.common.VehicleCompareEventHandler.init (Runtime class dictionary)
- web.client_web_api.common.VehicleCompareEventHandler — INHERITS → web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.common.VehicleStateEventHandler — DECLARES_METHOD → web.client_web_api.common.VehicleStateEventHandler._VehicleStateEventHandler__onVehicleStateChanged (Runtime class dictionary)
- web.client_web_api.common.VehicleStateEventHandler — DECLARES_METHOD → web.client_web_api.common.VehicleStateEventHandler._VehicleStateEventHandler__sendVehicleState (Runtime class dictionary)
- web.client_web_api.common.VehicleStateEventHandler — DECLARES_METHOD → web.client_web_api.common.VehicleStateEventHandler.fini (Runtime class dictionary)
- web.client_web_api.common.VehicleStateEventHandler — DECLARES_METHOD → web.client_web_api.common.VehicleStateEventHandler.init (Runtime class dictionary)
- web.client_web_api.common.VehicleStateEventHandler — INHERITS → web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.common.WebEventSender — DECLARES_METHOD → web.client_web_api.common.WebEventSender._createHandlers (Runtime class dictionary)
- web.client_web_api.common.WebEventSender — DECLARES_METHOD → web.client_web_api.common.WebEventSender.fini (Runtime class dictionary)
- web.client_web_api.common.WebEventSender — DECLARES_METHOD → web.client_web_api.common.WebEventSender.init (Runtime class dictionary)
- web.client_web_api.common.WebEventSender — DECLARES_METHOD → web.client_web_api.common.WebEventSender.sendEvent (Runtime class dictionary)
- web.client_web_api.common.WebEventSender — INHERITS → __builtin__.object (Runtime class __bases__)
- web.client_web_api.common — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- web.client_web_api.common — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:23Z | runtime_introspection | Read-only REPL inventory: 67 symbols and 69 relationships.
