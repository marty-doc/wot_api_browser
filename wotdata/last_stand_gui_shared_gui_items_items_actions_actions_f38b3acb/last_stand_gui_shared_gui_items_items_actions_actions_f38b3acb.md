# last_stand.gui.shared.gui_items.items_actions.actions runtime API

- Module: last_stand.gui.shared.gui_items.items_actions.actions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:02:48Z
- Symbols: 76
- Resources: 0

## Runtime symbols

### last_stand.gui.shared.gui_items.items_actions.actions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BigWorld", 
    "BuyAndExchangeStateEnum", 
    "BuyAndInstallConsumables", 
    "BuyAndInstallConsumablesProcessor", 
    "ITEM_PRICE_ZERO", 
    "ItemBuyProcessorMessage", 
    "LSBuyAndInstallConsumables", 
    "LSBuyAndInstallConsumablesProcessor", 
    "LSConsumablesInstallValidator", 
    "LSItemBuyProcessorMessage", 
    "Money", 
    "R", 
    "ZERO_MONEY", 
    "_needExchangeForBuy", 
    "absolute_import", 
    "adisp_async", 
    "backport", 
    "decorators", 
    "future_async", 
    "getConsumablesPrice", 
    "getLSConsumables", 
    "makeSuccess", 
    "proc_plugs", 
    "showTankSetupConfirmDialog"
  ]
}

### last_stand.gui.shared.gui_items.items_actions.actions.BuyAndExchangeStateEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BUY_CONTENT", 
    "BUY_NOT_REQUIRED", 
    "CAN_NOT_BUY", 
    "EXCHANGE_CONTENT", 
    "EXCHANGE_IN_PROCESS", 
    "EXCHANGE_NOT_REQUIRED", 
    "GOLD_NOT_ENOUGH", 
    "NEED_EXCHANGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumables

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_action"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall"
  ]
}

### last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumables._action

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumables", 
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

### last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BuyAndInstallConsumablesProcessor__getLayoutRaw", 
    "_errorHandler", 
    "_request", 
    "_setupPlugins", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._BuyAndInstallConsumablesProcessor__getLayoutRaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._setupPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor", 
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
    "first_line": 1350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ItemBuyProcessorMessage__getPrice", 
    "_getMsgCtx", 
    "_getOperation", 
    "_getSuccessMsgType"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage"
  ]
}

### last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage._ItemBuyProcessorMessage__getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage._getOperation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage._getSuccessMsgType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumables

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_LSBuyAndInstallConsumables__confirmOnlyExchange", 
    "_action", 
    "_confirm"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumables"
  ]
}

### last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumables._action

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumables", 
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

### last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumables._confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumables", 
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

### last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_LSBuyAndInstallConsumablesProcessor__getLayoutRaw", 
    "_request", 
    "_setupPlugins", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.BuyAndInstallConsumablesProcessor"
  ]
}

### last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor._LSBuyAndInstallConsumablesProcessor__getLayoutRaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor._setupPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor", 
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
    "filename": "last_stand/scripts/client/last_stand/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.LSConsumablesInstallValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getInstalled", 
    "_getLayout"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.ConsumablesInstallValidator"
  ]
}

### last_stand.gui.shared.gui_items.items_actions.actions.LSConsumablesInstallValidator._getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.LSConsumablesInstallValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.LSConsumablesInstallValidator._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.LSConsumablesInstallValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.LSItemBuyProcessorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMsgCtx"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.messages.items_processor_messages.ItemBuyProcessorMessage"
  ]
}

### last_stand.gui.shared.gui_items.items_actions.actions.LSItemBuyProcessorMessage._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.LSItemBuyProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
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

### last_stand.gui.shared.gui_items.items_actions.actions.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "function", 
      "other"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "values", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "currency", 
      "toCurrency", 
      "rate", 
      "default", 
      "useDiscounts"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "default"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 674, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "moneyTuple"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "values"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions._needExchangeForBuy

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

### last_stand.gui.shared.gui_items.items_actions.actions.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.getConsumablesPrice

- Kind: function
- Signature: (consumables)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "consumables"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.getLSConsumables

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSAccountEquipmentController.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.makeSuccess

- Kind: function
- Signature: (userMsg=, msgType=Information, auxData=, msgData=, msgPriority=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "userMsg", 
      "msgType", 
      "auxData", 
      "msgData", 
      "msgPriority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "<default:enumerations.EnumItem>", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.items_actions.actions.showTankSetupConfirmDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.shared.gui_items.items_actions.actions.BuyAndExchangeStateEnum — INHERITS → enum.Enum (Runtime class __bases__)
- last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._BuyAndInstallConsumablesProcessor__getLayoutRaw (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._errorHandler (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._request (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._setupPlugins (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._successHandler (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumables — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumables._action (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumables — INHERITS → gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall (Runtime class __bases__)
- last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage._ItemBuyProcessorMessage__getPrice (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage._getMsgCtx (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage._getOperation (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage._getSuccessMsgType (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage — INHERITS → gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage (Runtime class __bases__)
- last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor._LSBuyAndInstallConsumablesProcessor__getLayoutRaw (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor._request (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor._setupPlugins (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor._successHandler (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor — INHERITS → gui.shared.gui_items.processors.vehicle.BuyAndInstallConsumablesProcessor (Runtime class __bases__)
- last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumables — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumables._action (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumables — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumables._confirm (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumables — INHERITS → gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumables (Runtime class __bases__)
- last_stand.gui.shared.gui_items.items_actions.actions.LSConsumablesInstallValidator — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.LSConsumablesInstallValidator._getInstalled (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.LSConsumablesInstallValidator — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.LSConsumablesInstallValidator._getLayout (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.LSConsumablesInstallValidator — INHERITS → gui.shared.gui_items.processors.plugins.ConsumablesInstallValidator (Runtime class __bases__)
- last_stand.gui.shared.gui_items.items_actions.actions.LSItemBuyProcessorMessage — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.LSItemBuyProcessorMessage._getMsgCtx (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.LSItemBuyProcessorMessage — INHERITS → gui.shared.gui_items.processors.messages.items_processor_messages.ItemBuyProcessorMessage (Runtime class __bases__)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money._Money__convert (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money._copy (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money._setValue (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.apply (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.copy (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.exchange (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.extractMoneyDict (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.get (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.getCurrency (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.getNegative (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.getPositive (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.getSetCurrencies (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.getShortage (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.getSignValue (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.hasMoney (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.isCompound (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.isCurrencyDefined (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.isDefined (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.isSet (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.items (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.iterallitems (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.iteritems (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.makeFrom (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.makeFromMoneyTuple (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.makeMoney (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.replace (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.replaceAll (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.toAbs (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.toDict (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.toDictsList (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.toMoneyTuple (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.toNonNegative (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.items_actions.actions.Money.toSignDict (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_PROPERTY → last_stand.gui.shared.gui_items.items_actions.actions.Money.bpcoin (Runtime property descriptor)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_PROPERTY → last_stand.gui.shared.gui_items.items_actions.actions.Money.credits (Runtime property descriptor)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_PROPERTY → last_stand.gui.shared.gui_items.items_actions.actions.Money.crystal (Runtime property descriptor)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_PROPERTY → last_stand.gui.shared.gui_items.items_actions.actions.Money.currencies (Runtime property descriptor)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_PROPERTY → last_stand.gui.shared.gui_items.items_actions.actions.Money.equipCoin (Runtime property descriptor)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_PROPERTY → last_stand.gui.shared.gui_items.items_actions.actions.Money.eventCoin (Runtime property descriptor)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — DECLARES_PROPERTY → last_stand.gui.shared.gui_items.items_actions.actions.Money.gold (Runtime property descriptor)
- last_stand.gui.shared.gui_items.items_actions.actions.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.shared.gui_items.items_actions.actions — IMPORTS → BigWorld (Runtime module namespace reference)
- last_stand.gui.shared.gui_items.items_actions.actions — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.shared.gui_items.items_actions.actions — IMPORTS → gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- last_stand.gui.shared.gui_items.items_actions.actions — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)
- last_stand.gui.shared.gui_items.items_actions.actions — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:02:48Z | runtime_introspection | Read-only REPL inventory: 76 symbols and 74 relationships.
