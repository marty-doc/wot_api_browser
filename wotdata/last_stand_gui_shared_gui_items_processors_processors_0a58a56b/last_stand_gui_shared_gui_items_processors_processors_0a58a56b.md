# last_stand.gui.shared.gui_items.processors.processors runtime API

- Module: last_stand.gui.shared.gui_items.processors.processors
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:02:50Z
- Symbols: 72
- Resources: 0

## Runtime symbols

### last_stand.gui.shared.gui_items.processors.processors

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BigWorld", 
    "BuyBundleProcessor", 
    "CheckArtefact", 
    "Money", 
    "MoneyValidator", 
    "NotificationPriorityLevel", 
    "OpenArtefactProcessor", 
    "Processor", 
    "R", 
    "SM_TYPE", 
    "SystemMessages", 
    "absolute_import", 
    "backport", 
    "formatPrice", 
    "makeError"
  ]
}

### last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "MSG_KEY", 
    "_BuyBundleProcessor__pushSuccessMessage", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor._BuyBundleProcessor__pushSuccessMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/shared/gui_items/processors/processors.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor", 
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
    "filename": "last_stand/scripts/client/last_stand/gui/shared/gui_items/processors/processors.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/shared/gui_items/processors/processors.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor", 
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
    "filename": "last_stand/scripts/client/last_stand/gui/shared/gui_items/processors/processors.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.processors.processors.CheckArtefact

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

### last_stand.gui.shared.gui_items.processors.processors.CheckArtefact._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.CheckArtefact", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/shared/gui_items/processors/plugins.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.processors.processors.Money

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

### last_stand.gui.shared.gui_items.processors.processors.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money", 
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

### last_stand.gui.shared.gui_items.processors.processors.MoneyValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

### last_stand.gui.shared.gui_items.processors.processors.MoneyValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.MoneyValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/plugins.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.processors.processors.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.shared.gui_items.processors.processors.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.NotificationPriorityLevel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/notifications.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.processors.processors.OpenArtefactProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "MSG_KEY", 
    "MSG_TYPE", 
    "_errorHandler", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### last_stand.gui.shared.gui_items.processors.processors.OpenArtefactProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.OpenArtefactProcessor", 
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
    "filename": "last_stand/scripts/client/last_stand/gui/shared/gui_items/processors/processors.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.processors.processors.OpenArtefactProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.OpenArtefactProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/shared/gui_items/processors/processors.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.processors.processors.Processor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "PLUGIN_RES_CODE", 
    "_Processor__confirm", 
    "_Processor__validate", 
    "_errorHandler", 
    "_getResCodeHandler", 
    "_lockedVehicleHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "addPlugin", 
    "addPlugins", 
    "getPluginsByType", 
    "itemsCache", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.shared.gui_items.processors.processors.Processor._Processor__confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor", 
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

### last_stand.gui.shared.gui_items.processors.processors.Processor._Processor__validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor", 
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

### last_stand.gui.shared.gui_items.processors.processors.Processor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.processors.processors.Processor._getResCodeHandler

- Kind: method
- Signature: (self, code, baseHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "baseHandler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.processors.processors.Processor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.processors.processors.Processor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.processors.processors.Processor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "code", 
      "callback", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.processors.processors.Processor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.processors.processors.Processor.addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plugin"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.processors.processors.Processor.addPlugins

- Kind: method
- Signature: (self, plugins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plugins"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.processors.processors.Processor.getPluginsByType

- Kind: method
- Signature: (self, pluginType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pluginType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.processors.processors.Processor.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor", 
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

### last_stand.gui.shared.gui_items.processors.processors.formatPrice

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "price", 
      "reverse", 
      "currency", 
      "useIcon", 
      "useStyle", 
      "ignoreZeros", 
      "justValue"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "credits", 
      "False", 
      "False", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/formatters/__init__.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.processors.processors.makeError

- Kind: function
- Signature: (userMsg=, msgType=Error, auxData=, msgData=, msgPriority=)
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
    "first_line": 27, 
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

- last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor._BuyBundleProcessor__pushSuccessMessage (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor._errorHandler (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor._request (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor._successHandler (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- last_stand.gui.shared.gui_items.processors.processors.CheckArtefact — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.CheckArtefact._validate (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.CheckArtefact — INHERITS → gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- last_stand.gui.shared.gui_items.processors.processors.MoneyValidator — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.MoneyValidator._validate (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.MoneyValidator — INHERITS → gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money._Money__convert (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money._copy (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money._setValue (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.apply (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.copy (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.exchange (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.extractMoneyDict (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.get (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.getCurrency (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.getNegative (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.getPositive (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.getSetCurrencies (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.getShortage (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.getSignValue (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.hasMoney (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.isCompound (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.isCurrencyDefined (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.isDefined (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.isSet (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.items (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.iterallitems (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.iteritems (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.makeFrom (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.makeFromMoneyTuple (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.makeMoney (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.replace (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.replaceAll (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.toAbs (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.toDict (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.toDictsList (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.toMoneyTuple (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.toNonNegative (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Money.toSignDict (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_PROPERTY → last_stand.gui.shared.gui_items.processors.processors.Money.bpcoin (Runtime property descriptor)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_PROPERTY → last_stand.gui.shared.gui_items.processors.processors.Money.credits (Runtime property descriptor)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_PROPERTY → last_stand.gui.shared.gui_items.processors.processors.Money.crystal (Runtime property descriptor)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_PROPERTY → last_stand.gui.shared.gui_items.processors.processors.Money.currencies (Runtime property descriptor)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_PROPERTY → last_stand.gui.shared.gui_items.processors.processors.Money.equipCoin (Runtime property descriptor)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_PROPERTY → last_stand.gui.shared.gui_items.processors.processors.Money.eventCoin (Runtime property descriptor)
- last_stand.gui.shared.gui_items.processors.processors.Money — DECLARES_PROPERTY → last_stand.gui.shared.gui_items.processors.processors.Money.gold (Runtime property descriptor)
- last_stand.gui.shared.gui_items.processors.processors.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.shared.gui_items.processors.processors.NotificationPriorityLevel — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.shared.gui_items.processors.processors.OpenArtefactProcessor — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.OpenArtefactProcessor._errorHandler (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.OpenArtefactProcessor — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.OpenArtefactProcessor._request (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.OpenArtefactProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- last_stand.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Processor._Processor__confirm (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Processor._Processor__validate (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Processor._errorHandler (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Processor._getResCodeHandler (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Processor._lockedVehicleHandler (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Processor._request (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Processor._response (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Processor._successHandler (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Processor.addPlugin (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Processor.addPlugins (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Processor.getPluginsByType (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.processors.Processor.request (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Processor — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.shared.gui_items.processors.processors — IMPORTS → BigWorld (Runtime module namespace reference)
- last_stand.gui.shared.gui_items.processors.processors — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- last_stand.gui.shared.gui_items.processors.processors — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:02:50Z | runtime_introspection | Read-only REPL inventory: 72 symbols and 72 relationships.
