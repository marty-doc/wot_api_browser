# gui.ClientUpdateManager runtime API

- Module: gui.ClientUpdateManager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:48Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.ClientUpdateManager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### gui.ClientUpdateManager.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ClientUpdateManager.Currency"
}

### gui.ClientUpdateManager.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ClientUpdateManager.Currency"
}

### gui.ClientUpdateManager.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ClientUpdateManager.Currency"
}

### gui.ClientUpdateManager._ClientUpdateManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.ClientUpdateManager._ClientUpdateManager._ClientUpdateManager__processPath

- Kind: method
- Signature: (self, diffpath, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.ClientUpdateManager._ClientUpdateManager._ClientUpdateManager__subscribeHandler

- Kind: method
- Signature: (self, handler, diffpath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.ClientUpdateManager._ClientUpdateManager._ClientUpdateManager__unsubscribeHandler

- Kind: method
- Signature: (self, handler, diffpath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.ClientUpdateManager._ClientUpdateManager.addCallback

- Kind: method
- Signature: (self, diffpath, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.ClientUpdateManager._ClientUpdateManager.addCallbacks

- Kind: method
- Signature: (self, map_of_handlers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.ClientUpdateManager._ClientUpdateManager.addCurrencyCallback

- Kind: method
- Signature: (self, currency, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.ClientUpdateManager._ClientUpdateManager.addMoneyCallback

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.ClientUpdateManager._ClientUpdateManager.removeCallback

- Kind: method
- Signature: (self, diffpath, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.ClientUpdateManager._ClientUpdateManager.removeCurrencyCallback

- Kind: method
- Signature: (self, currency, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.ClientUpdateManager._ClientUpdateManager.removeObjectCallbacks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.ClientUpdateManager._ClientUpdateManager.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ClientUpdateManager._ClientUpdateManager"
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
  "callable": true
}

### gui.ClientUpdateManager.viewitems

- Kind: function
- Signature: (obj, **kwargs)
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

- 2026-12-12T22:44:53Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 20 relationships.
- 2026-12-13T12:19:48Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 20 relationships.
