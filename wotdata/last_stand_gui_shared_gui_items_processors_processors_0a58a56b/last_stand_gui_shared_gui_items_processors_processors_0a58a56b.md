# last_stand.gui.shared.gui_items.processors.processors runtime API

- Module: last_stand.gui.shared.gui_items.processors.processors
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:40Z
- Symbols: 72
- Resources: 0

## Runtime symbols

### last_stand.gui.shared.gui_items.processors.processors

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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
  "attribute_count": 8, 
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
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor"
}

### last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor"
}

### last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor"
}

### last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor"
}

### last_stand.gui.shared.gui_items.processors.processors.CheckArtefact

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.CheckArtefact"
}

### last_stand.gui.shared.gui_items.processors.processors.Money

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

### last_stand.gui.shared.gui_items.processors.processors.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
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
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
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
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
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
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

### last_stand.gui.shared.gui_items.processors.processors.MoneyValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.MoneyValidator"
}

### last_stand.gui.shared.gui_items.processors.processors.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.NotificationPriorityLevel"
}

### last_stand.gui.shared.gui_items.processors.processors.OpenArtefactProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.OpenArtefactProcessor"
}

### last_stand.gui.shared.gui_items.processors.processors.OpenArtefactProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.OpenArtefactProcessor"
}

### last_stand.gui.shared.gui_items.processors.processors.Processor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor"
}

### last_stand.gui.shared.gui_items.processors.processors.Processor._Processor__validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor"
}

### last_stand.gui.shared.gui_items.processors.processors.Processor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor"
}

### last_stand.gui.shared.gui_items.processors.processors.Processor._getResCodeHandler

- Kind: method
- Signature: (self, code, baseHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor"
}

### last_stand.gui.shared.gui_items.processors.processors.Processor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor"
}

### last_stand.gui.shared.gui_items.processors.processors.Processor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor"
}

### last_stand.gui.shared.gui_items.processors.processors.Processor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor"
}

### last_stand.gui.shared.gui_items.processors.processors.Processor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor"
}

### last_stand.gui.shared.gui_items.processors.processors.Processor.addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor"
}

### last_stand.gui.shared.gui_items.processors.processors.Processor.addPlugins

- Kind: method
- Signature: (self, plugins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor"
}

### last_stand.gui.shared.gui_items.processors.processors.Processor.getPluginsByType

- Kind: method
- Signature: (self, pluginType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor"
}

### last_stand.gui.shared.gui_items.processors.processors.Processor.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor"
}

### last_stand.gui.shared.gui_items.processors.processors.formatPrice

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.shared.gui_items.processors.processors.makeError

- Kind: function
- Signature: (userMsg=, msgType=Error, auxData=, msgData=, msgPriority=)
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

- 2026-12-13T12:33:40Z | runtime_introspection | Read-only REPL inventory: 72 symbols and 72 relationships.
