# gui.ClientUpdateManager runtime API

- Module: gui.ClientUpdateManager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:48Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.ClientUpdateManager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "Currency", 
    "_ClientUpdateManager", 
    "absolute_import", 
    "functools", 
    "g_clientUpdateManager", 
    "inspect", 
    "safeExecute", 
    "viewitems"
  ]
}

### gui.ClientUpdateManager.Currency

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

### gui.ClientUpdateManager.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ClientUpdateManager.Currency", 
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

### gui.ClientUpdateManager.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ClientUpdateManager.Currency", 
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

### gui.ClientUpdateManager.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ClientUpdateManager.Currency", 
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

### gui.ClientUpdateManager._ClientUpdateManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "EVENT_TYPE_DELIMITER", 
    "_ClientUpdateManager__clearRemoved", 
    "_ClientUpdateManager__processPath", 
    "_ClientUpdateManager__subscribeHandler", 
    "_ClientUpdateManager__unsubscribeHandler", 
    "addCallback", 
    "addCallbacks", 
    "addCurrencyCallback", 
    "addMoneyCallback", 
    "removeCallback", 
    "removeCurrencyCallback", 
    "removeObjectCallbacks", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.ClientUpdateManager._ClientUpdateManager._ClientUpdateManager__clearRemoved

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ClientUpdateManager.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ClientUpdateManager._ClientUpdateManager._ClientUpdateManager__processPath

- Kind: method
- Signature: (self, diffpath, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diffpath", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ClientUpdateManager.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ClientUpdateManager._ClientUpdateManager._ClientUpdateManager__subscribeHandler

- Kind: method
- Signature: (self, handler, diffpath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "handler", 
      "diffpath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ClientUpdateManager.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ClientUpdateManager._ClientUpdateManager._ClientUpdateManager__unsubscribeHandler

- Kind: method
- Signature: (self, handler, diffpath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "handler", 
      "diffpath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ClientUpdateManager.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ClientUpdateManager._ClientUpdateManager.addCallback

- Kind: method
- Signature: (self, diffpath, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diffpath", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ClientUpdateManager.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ClientUpdateManager._ClientUpdateManager.addCallbacks

- Kind: method
- Signature: (self, map_of_handlers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "map_of_handlers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ClientUpdateManager.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ClientUpdateManager._ClientUpdateManager.addCurrencyCallback

- Kind: method
- Signature: (self, currency, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ClientUpdateManager.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ClientUpdateManager._ClientUpdateManager.addMoneyCallback

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ClientUpdateManager.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ClientUpdateManager._ClientUpdateManager.removeCallback

- Kind: method
- Signature: (self, diffpath, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diffpath", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ClientUpdateManager.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ClientUpdateManager._ClientUpdateManager.removeCurrencyCallback

- Kind: method
- Signature: (self, currency, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ClientUpdateManager.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ClientUpdateManager._ClientUpdateManager.removeObjectCallbacks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "obj_instance", 
      "force"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/ClientUpdateManager.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ClientUpdateManager._ClientUpdateManager.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ClientUpdateManager.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ClientUpdateManager.g_clientUpdateManager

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

### gui.ClientUpdateManager.safeExecute

- Kind: function
- Signature: (function)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "function"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ClientUpdateManager.viewitems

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
    "first_line": 272, 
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

- gui.ClientUpdateManager.Currency — DECLARES_METHOD → gui.ClientUpdateManager.Currency.convertExternal (Runtime class dictionary)
- gui.ClientUpdateManager.Currency — DECLARES_METHOD → gui.ClientUpdateManager.Currency.currencyExternalName (Runtime class dictionary)
- gui.ClientUpdateManager.Currency — DECLARES_METHOD → gui.ClientUpdateManager.Currency.currencyInternalName (Runtime class dictionary)
- gui.ClientUpdateManager.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.ClientUpdateManager._ClientUpdateManager — DECLARES_METHOD → gui.ClientUpdateManager._ClientUpdateManager._ClientUpdateManager__clearRemoved (Runtime class dictionary)
- gui.ClientUpdateManager._ClientUpdateManager — DECLARES_METHOD → gui.ClientUpdateManager._ClientUpdateManager._ClientUpdateManager__processPath (Runtime class dictionary)
- gui.ClientUpdateManager._ClientUpdateManager — DECLARES_METHOD → gui.ClientUpdateManager._ClientUpdateManager._ClientUpdateManager__subscribeHandler (Runtime class dictionary)
- gui.ClientUpdateManager._ClientUpdateManager — DECLARES_METHOD → gui.ClientUpdateManager._ClientUpdateManager._ClientUpdateManager__unsubscribeHandler (Runtime class dictionary)
- gui.ClientUpdateManager._ClientUpdateManager — DECLARES_METHOD → gui.ClientUpdateManager._ClientUpdateManager.addCallback (Runtime class dictionary)
- gui.ClientUpdateManager._ClientUpdateManager — DECLARES_METHOD → gui.ClientUpdateManager._ClientUpdateManager.addCallbacks (Runtime class dictionary)
- gui.ClientUpdateManager._ClientUpdateManager — DECLARES_METHOD → gui.ClientUpdateManager._ClientUpdateManager.addCurrencyCallback (Runtime class dictionary)
- gui.ClientUpdateManager._ClientUpdateManager — DECLARES_METHOD → gui.ClientUpdateManager._ClientUpdateManager.addMoneyCallback (Runtime class dictionary)
- gui.ClientUpdateManager._ClientUpdateManager — DECLARES_METHOD → gui.ClientUpdateManager._ClientUpdateManager.removeCallback (Runtime class dictionary)
- gui.ClientUpdateManager._ClientUpdateManager — DECLARES_METHOD → gui.ClientUpdateManager._ClientUpdateManager.removeCurrencyCallback (Runtime class dictionary)
- gui.ClientUpdateManager._ClientUpdateManager — DECLARES_METHOD → gui.ClientUpdateManager._ClientUpdateManager.removeObjectCallbacks (Runtime class dictionary)
- gui.ClientUpdateManager._ClientUpdateManager — DECLARES_METHOD → gui.ClientUpdateManager._ClientUpdateManager.update (Runtime class dictionary)
- gui.ClientUpdateManager._ClientUpdateManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.ClientUpdateManager — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.ClientUpdateManager — IMPORTS → functools (Runtime module namespace reference)
- gui.ClientUpdateManager — IMPORTS → inspect (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:48Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 20 relationships.
