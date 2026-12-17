# gui.shared.gui_items.processors.goodies runtime API

- Module: gui.shared.gui_items.processors.goodies
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:45:39Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.processors.goodies

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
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
  "attribute_count": 3, 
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
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterActivator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/goodies.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.goodies.BoosterActivator._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterActivator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/goodies.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.goodies.BoosterActivator._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterActivator", 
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
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.goodies.BoosterBuyer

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

### gui.shared.gui_items.processors.goodies.BoosterBuyer._getOpPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterBuyer", 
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

### gui.shared.gui_items.processors.goodies.BoosterBuyer._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterBuyer", 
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

### gui.shared.gui_items.processors.goodies.BoosterBuyer._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterBuyer", 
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

### gui.shared.gui_items.processors.goodies.BoosterProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterProcessor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/goodies.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.goodies.BoosterProcessor._formMessage

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/goodies.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.goodies.BoosterProcessor._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/goodies.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.goodies.BoosterProcessor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterProcessor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/goodies.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.goodies.BoosterSeller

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

### gui.shared.gui_items.processors.goodies.BoosterSeller._getOpPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterSeller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/goodies.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.goodies.BoosterSeller._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterSeller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/goodies.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.goodies.BoosterSeller._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterSeller", 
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
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.goodies.BoosterTradeProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterTradeProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/goodies.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.goodies.BoosterTradeProcessor._getOpPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.BoosterTradeProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/goodies.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.goodies.Currency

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

### gui.shared.gui_items.processors.goodies.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Currency", 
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

### gui.shared.gui_items.processors.goodies.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Currency", 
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

### gui.shared.gui_items.processors.goodies.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Currency", 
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

### gui.shared.gui_items.processors.goodies.ItemPrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "gui.shared.gui_items.processors.goodies.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.goodies.ItemPrice.getActionPrcAsMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.goodies.ItemPrice.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.ItemPrice", 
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
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.goodies.ItemPrice.isActionPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.goodies.ItemPrice.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

### gui.shared.gui_items.processors.goodies.Processor._Processor__confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor", 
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

### gui.shared.gui_items.processors.goodies.Processor._Processor__validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor", 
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

### gui.shared.gui_items.processors.goodies.Processor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor", 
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

### gui.shared.gui_items.processors.goodies.Processor._getResCodeHandler

- Kind: method
- Signature: (self, code, baseHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor", 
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

### gui.shared.gui_items.processors.goodies.Processor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor", 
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

### gui.shared.gui_items.processors.goodies.Processor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor", 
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

### gui.shared.gui_items.processors.goodies.Processor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor", 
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

### gui.shared.gui_items.processors.goodies.Processor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor", 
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

### gui.shared.gui_items.processors.goodies.Processor.addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor", 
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

### gui.shared.gui_items.processors.goodies.Processor.addPlugins

- Kind: method
- Signature: (self, plugins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor", 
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

### gui.shared.gui_items.processors.goodies.Processor.getPluginsByType

- Kind: method
- Signature: (self, pluginType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor", 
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

### gui.shared.gui_items.processors.goodies.Processor.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.goodies.Processor", 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "code"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/__init__.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.goodies.formatPrice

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

### gui.shared.gui_items.processors.goodies.makeI18nError

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "sysMsgKey", 
      "defaultSysMsgKey", 
      "auxData"
    ], 
    "code_flags": 16463, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.processors.goodies.makeI18nSuccess

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sysMsgKey", 
      "auxData"
    ], 
    "code_flags": 16463, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 31, 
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

- 2026-12-17T12:45:39Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 52 relationships.
