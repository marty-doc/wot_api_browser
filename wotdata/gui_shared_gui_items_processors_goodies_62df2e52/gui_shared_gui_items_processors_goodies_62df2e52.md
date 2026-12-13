# gui.shared.gui_items.processors.goodies runtime API

- Module: gui.shared.gui_items.processors.goodies
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:14Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.processors.goodies

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "AccountCommands", 
    "BigWorld", 
    "BoosterActivator", 
    "BoosterBuyer", 
    "BoosterProcessor", 
    "BoosterSeller", 
    "BoosterTradeProcessor", 
    "CURRENCY_TO_SM_TYPE", 
    "Currency", 
    "ItemPrice", 
    "Processor", 
    "SM_TYPE", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "code2str", 
    "formatPrice", 
    "logging", 
    "makeI18nError", 
    "makeI18nSuccess", 
    "proc_plugs", 
    "typing"
  ]
}

### gui.shared.gui_items.processors.goodies.BoosterActivator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getMsgCtx", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.goodies.BoosterProcessor"
  ]
}

### gui.shared.gui_items.processors.goodies.BoosterActivator._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterActivator"
}

### gui.shared.gui_items.processors.goodies.BoosterActivator._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterActivator"
}

### gui.shared.gui_items.processors.goodies.BoosterActivator._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterActivator"
}

### gui.shared.gui_items.processors.goodies.BoosterBuyer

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

### gui.shared.gui_items.processors.goodies.BoosterBuyer._getOpPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterBuyer"
}

### gui.shared.gui_items.processors.goodies.BoosterBuyer._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterBuyer"
}

### gui.shared.gui_items.processors.goodies.BoosterBuyer._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterBuyer"
}

### gui.shared.gui_items.processors.goodies.BoosterProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_errorHandler", 
    "_formMessage", 
    "_getMsgCtx", 
    "_response"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.goodies.BoosterProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterProcessor"
}

### gui.shared.gui_items.processors.goodies.BoosterProcessor._formMessage

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterProcessor"
}

### gui.shared.gui_items.processors.goodies.BoosterProcessor._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterProcessor"
}

### gui.shared.gui_items.processors.goodies.BoosterProcessor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterProcessor"
}

### gui.shared.gui_items.processors.goodies.BoosterSeller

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

### gui.shared.gui_items.processors.goodies.BoosterSeller._getOpPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterSeller"
}

### gui.shared.gui_items.processors.goodies.BoosterSeller._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterSeller"
}

### gui.shared.gui_items.processors.goodies.BoosterSeller._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterSeller"
}

### gui.shared.gui_items.processors.goodies.BoosterTradeProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getMsgCtx", 
    "_getOpPrice"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.goodies.BoosterProcessor"
  ]
}

### gui.shared.gui_items.processors.goodies.BoosterTradeProcessor._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterTradeProcessor"
}

### gui.shared.gui_items.processors.goodies.BoosterTradeProcessor._getOpPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterTradeProcessor"
}

### gui.shared.gui_items.processors.goodies.Currency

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

### gui.shared.gui_items.processors.goodies.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Currency"
}

### gui.shared.gui_items.processors.goodies.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Currency"
}

### gui.shared.gui_items.processors.goodies.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Currency"
}

### gui.shared.gui_items.processors.goodies.ItemPrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_ItemPrice__defPrice", 
    "_ItemPrice__price", 
    "defPrice", 
    "getActionPrc", 
    "getActionPrcAsMoney", 
    "getCurrency", 
    "isActionPrice", 
    "isDefined", 
    "price"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.processors.goodies.ItemPrice.defPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.goodies.ItemPrice"
}

### gui.shared.gui_items.processors.goodies.ItemPrice.getActionPrc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.ItemPrice"
}

### gui.shared.gui_items.processors.goodies.ItemPrice.getActionPrcAsMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.ItemPrice"
}

### gui.shared.gui_items.processors.goodies.ItemPrice.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.ItemPrice"
}

### gui.shared.gui_items.processors.goodies.ItemPrice.isActionPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.ItemPrice"
}

### gui.shared.gui_items.processors.goodies.ItemPrice.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.ItemPrice"
}

### gui.shared.gui_items.processors.goodies.ItemPrice.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.goodies.ItemPrice"
}

### gui.shared.gui_items.processors.goodies.Processor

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

### gui.shared.gui_items.processors.goodies.Processor._Processor__confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor"
}

### gui.shared.gui_items.processors.goodies.Processor._Processor__validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor"
}

### gui.shared.gui_items.processors.goodies.Processor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor"
}

### gui.shared.gui_items.processors.goodies.Processor._getResCodeHandler

- Kind: method
- Signature: (self, code, baseHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor"
}

### gui.shared.gui_items.processors.goodies.Processor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor"
}

### gui.shared.gui_items.processors.goodies.Processor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor"
}

### gui.shared.gui_items.processors.goodies.Processor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor"
}

### gui.shared.gui_items.processors.goodies.Processor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor"
}

### gui.shared.gui_items.processors.goodies.Processor.addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor"
}

### gui.shared.gui_items.processors.goodies.Processor.addPlugins

- Kind: method
- Signature: (self, plugins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor"
}

### gui.shared.gui_items.processors.goodies.Processor.getPluginsByType

- Kind: method
- Signature: (self, pluginType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor"
}

### gui.shared.gui_items.processors.goodies.Processor.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor"
}

### gui.shared.gui_items.processors.goodies._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.shared.gui_items.processors.goodies.code2str

- Kind: function
- Signature: (code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.goodies.formatPrice

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.goodies.makeI18nError

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.goodies.makeI18nSuccess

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

- gui.shared.gui_items.processors.goodies.BoosterActivator — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.BoosterActivator._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.BoosterActivator — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.BoosterActivator._request (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.BoosterActivator — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.BoosterActivator._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.BoosterActivator — INHERITS → gui.shared.gui_items.processors.goodies.BoosterProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.goodies.BoosterBuyer — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.BoosterBuyer._getOpPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.BoosterBuyer — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.BoosterBuyer._request (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.BoosterBuyer — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.BoosterBuyer._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.BoosterBuyer — INHERITS → gui.shared.gui_items.processors.goodies.BoosterTradeProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.goodies.BoosterProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.BoosterProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.BoosterProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.BoosterProcessor._formMessage (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.BoosterProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.BoosterProcessor._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.BoosterProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.BoosterProcessor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.BoosterProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.goodies.BoosterSeller — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.BoosterSeller._getOpPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.BoosterSeller — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.BoosterSeller._request (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.BoosterSeller — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.BoosterSeller._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.BoosterSeller — INHERITS → gui.shared.gui_items.processors.goodies.BoosterTradeProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.goodies.BoosterTradeProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.BoosterTradeProcessor._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.BoosterTradeProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.BoosterTradeProcessor._getOpPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.BoosterTradeProcessor — INHERITS → gui.shared.gui_items.processors.goodies.BoosterProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.goodies.Currency — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.Currency.convertExternal (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.Currency — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.Currency — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.processors.goodies.ItemPrice — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.ItemPrice — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.ItemPrice — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.ItemPrice.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.ItemPrice — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.ItemPrice.isActionPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.ItemPrice — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.ItemPrice.isDefined (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.ItemPrice — DECLARES_PROPERTY → gui.shared.gui_items.processors.goodies.ItemPrice.defPrice (Runtime property descriptor)
- gui.shared.gui_items.processors.goodies.ItemPrice — DECLARES_PROPERTY → gui.shared.gui_items.processors.goodies.ItemPrice.price (Runtime property descriptor)
- gui.shared.gui_items.processors.goodies.ItemPrice — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.goodies.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.Processor._Processor__confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.Processor._Processor__validate (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.Processor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.Processor._getResCodeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.Processor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.Processor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.Processor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.Processor.addPlugin (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.Processor.addPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.Processor.getPluginsByType (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.goodies.Processor.request (Runtime class dictionary)
- gui.shared.gui_items.processors.goodies.Processor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.goodies — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.processors.goodies — IMPORTS → AccountCommands (Runtime module namespace reference)
- gui.shared.gui_items.processors.goodies — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.gui_items.processors.goodies — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.processors.goodies — IMPORTS → gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- gui.shared.gui_items.processors.goodies — IMPORTS → logging (Runtime module namespace reference)
- gui.shared.gui_items.processors.goodies — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:14Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 52 relationships.
