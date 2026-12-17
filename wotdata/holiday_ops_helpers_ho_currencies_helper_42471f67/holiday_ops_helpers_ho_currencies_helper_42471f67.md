# holiday_ops.helpers.ho_currencies_helper runtime API

- Module: holiday_ops.helpers.ho_currencies_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:56:16Z
- Symbols: 42
- Resources: 0

## Runtime symbols

### holiday_ops.helpers.ho_currencies_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DynamicMoney", 
    "Event", 
    "EventManager", 
    "HOCurrenciesHelper", 
    "HOCurrency", 
    "IItemsCache", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager", 
    "getCoinToken", 
    "getCoinType", 
    "getHOGeneralConfig", 
    "typing", 
    "viewvalues"
  ]
}

### holiday_ops.helpers.ho_currencies_helper.DynamicMoney

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "UNDEFINED", 
    "isCompound", 
    "isDynCompound", 
    "isSpecCompound", 
    "toMoneyTuple"
  ], 
  "bases": [
    "gui.shared.money.Money"
  ]
}

### holiday_ops.helpers.ho_currencies_helper.DynamicMoney.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.DynamicMoney", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 931, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_currencies_helper.DynamicMoney.isDynCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.DynamicMoney", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_currencies_helper.DynamicMoney.isSpecCompound

- Kind: method
- Signature: (self, currencies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.DynamicMoney", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currencies"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 941, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_currencies_helper.DynamicMoney.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.DynamicMoney", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 946, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_currencies_helper.Event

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

### holiday_ops.helpers.ho_currencies_helper.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.Event", 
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

### holiday_ops.helpers.ho_currencies_helper.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_currencies_helper.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_currencies_helper.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.EventManager"
}

### holiday_ops.helpers.ho_currencies_helper.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_HOCurrenciesHelper__addEventHandlers", 
    "_HOCurrenciesHelper__initBalanceCurrencies", 
    "_HOCurrenciesHelper__itemsCache", 
    "_HOCurrenciesHelper__onTokensChanged", 
    "_HOCurrenciesHelper__removeEventHandlers", 
    "_HOCurrenciesHelper__updateBalanceCurrencies", 
    "_HOCurrenciesHelper__updateCoinsCount", 
    "_HOCurrenciesHelper__updateDynamicCurrencies", 
    "calculateInitialValueByReceived", 
    "clear", 
    "getCoins", 
    "getCoinsCount", 
    "getResourceBalance", 
    "getResourceConverterCoefficients", 
    "getResourcesBalance", 
    "onLobbyInited"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper._HOCurrenciesHelper__addEventHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_currencies_helper.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper._HOCurrenciesHelper__initBalanceCurrencies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_currencies_helper.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper._HOCurrenciesHelper__onTokensChanged

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_currencies_helper.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper._HOCurrenciesHelper__removeEventHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_currencies_helper.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper._HOCurrenciesHelper__updateBalanceCurrencies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_currencies_helper.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper._HOCurrenciesHelper__updateCoinsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_currencies_helper.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper._HOCurrenciesHelper__updateDynamicCurrencies

- Kind: method
- Signature: (self, currencies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currencies"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_currencies_helper.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.calculateInitialValueByReceived

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_currencies_helper.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_currencies_helper.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.getCoins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_currencies_helper.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.getCoinsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_currencies_helper.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.getResourceBalance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currencyCode", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_currencies_helper.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.getResourceConverterCoefficients

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_currencies_helper.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.getResourcesBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_currencies_helper.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.onLobbyInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_currencies_helper.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_currencies_helper.HOCurrency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "AMBER", 
    "CRYSTAL", 
    "EMERALD", 
    "IRON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_currencies_helper.IItemsCache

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

### holiday_ops.helpers.ho_currencies_helper.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.IItemsCache"
}

### holiday_ops.helpers.ho_currencies_helper.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.IItemsCache", 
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

### holiday_ops.helpers.ho_currencies_helper.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.IItemsCache", 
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

### holiday_ops.helpers.ho_currencies_helper.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.IItemsCache"
}

### holiday_ops.helpers.ho_currencies_helper.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.IItemsCache", 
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

### holiday_ops.helpers.ho_currencies_helper.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.IItemsCache", 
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

### holiday_ops.helpers.ho_currencies_helper.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.IItemsCache"
}

### holiday_ops.helpers.ho_currencies_helper.g_clientUpdateManager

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

### holiday_ops.helpers.ho_currencies_helper.getCoinToken

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/gift_machine_helper.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_currencies_helper.getCoinType

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/gift_machine_helper.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_currencies_helper.getHOGeneralConfig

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.helpers.ho_currencies_helper.viewvalues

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.helpers.ho_currencies_helper.DynamicMoney — DECLARES_METHOD → holiday_ops.helpers.ho_currencies_helper.DynamicMoney.isCompound (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.DynamicMoney — DECLARES_METHOD → holiday_ops.helpers.ho_currencies_helper.DynamicMoney.isDynCompound (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.DynamicMoney — DECLARES_METHOD → holiday_ops.helpers.ho_currencies_helper.DynamicMoney.isSpecCompound (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.DynamicMoney — DECLARES_METHOD → holiday_ops.helpers.ho_currencies_helper.DynamicMoney.toMoneyTuple (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.DynamicMoney — INHERITS → gui.shared.money.Money (Runtime class __bases__)
- holiday_ops.helpers.ho_currencies_helper.EventManager — DECLARES_METHOD → holiday_ops.helpers.ho_currencies_helper.EventManager.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.EventManager — DECLARES_METHOD → holiday_ops.helpers.ho_currencies_helper.EventManager.register (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.EventManager — DECLARES_PROPERTY → holiday_ops.helpers.ho_currencies_helper.EventManager.hasAnyListener (Runtime property descriptor)
- holiday_ops.helpers.ho_currencies_helper.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_currencies_helper.Event — DECLARES_METHOD → holiday_ops.helpers.ho_currencies_helper.Event.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper — DECLARES_METHOD → holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper._HOCurrenciesHelper__addEventHandlers (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper — DECLARES_METHOD → holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper._HOCurrenciesHelper__initBalanceCurrencies (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper — DECLARES_METHOD → holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper._HOCurrenciesHelper__onTokensChanged (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper — DECLARES_METHOD → holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper._HOCurrenciesHelper__removeEventHandlers (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper — DECLARES_METHOD → holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper._HOCurrenciesHelper__updateBalanceCurrencies (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper — DECLARES_METHOD → holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper._HOCurrenciesHelper__updateCoinsCount (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper — DECLARES_METHOD → holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper._HOCurrenciesHelper__updateDynamicCurrencies (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper — DECLARES_METHOD → holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.calculateInitialValueByReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper — DECLARES_METHOD → holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper — DECLARES_METHOD → holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.getCoins (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper — DECLARES_METHOD → holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.getCoinsCount (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper — DECLARES_METHOD → holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.getResourceBalance (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper — DECLARES_METHOD → holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.getResourceConverterCoefficients (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper — DECLARES_METHOD → holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.getResourcesBalance (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper — DECLARES_METHOD → holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.onLobbyInited (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_currencies_helper.HOCurrency — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_currencies_helper.IItemsCache — DECLARES_METHOD → holiday_ops.helpers.ho_currencies_helper.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.IItemsCache — DECLARES_METHOD → holiday_ops.helpers.ho_currencies_helper.IItemsCache.init (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.IItemsCache — DECLARES_METHOD → holiday_ops.helpers.ho_currencies_helper.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.IItemsCache — DECLARES_METHOD → holiday_ops.helpers.ho_currencies_helper.IItemsCache.update (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.IItemsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_currencies_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.helpers.ho_currencies_helper.IItemsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_currencies_helper.IItemsCache.items (Runtime property descriptor)
- holiday_ops.helpers.ho_currencies_helper.IItemsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_currencies_helper.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.helpers.ho_currencies_helper.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.helpers.ho_currencies_helper — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- holiday_ops.helpers.ho_currencies_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.helpers.ho_currencies_helper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:56:16Z | runtime_introspection | Read-only REPL inventory: 42 symbols and 39 relationships.
