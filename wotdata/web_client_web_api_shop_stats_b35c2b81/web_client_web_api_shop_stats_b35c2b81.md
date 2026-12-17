# web.client_web_api.shop.stats runtime API

- Module: web.client_web_api.shop.stats
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:25Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### web.client_web_api.shop.stats

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BalanceEventHandler", 
    "C2WHandler", 
    "Currency", 
    "IItemsCache", 
    "IWalletController", 
    "absolute_import", 
    "c2w", 
    "dependency", 
    "formatBalance", 
    "formatWalletCurrencyStatuses", 
    "g_clientUpdateManager"
  ]
}

### web.client_web_api.shop.stats.BalanceEventHandler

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

### web.client_web_api.shop.stats.BalanceEventHandler._BalanceEventHandler__onBalanceUpdate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.stats.BalanceEventHandler", 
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

### web.client_web_api.shop.stats.BalanceEventHandler._BalanceEventHandler__onWalletUpdate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.stats.BalanceEventHandler", 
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

### web.client_web_api.shop.stats.BalanceEventHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.stats.BalanceEventHandler", 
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

### web.client_web_api.shop.stats.BalanceEventHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.stats.BalanceEventHandler", 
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

### web.client_web_api.shop.stats.C2WHandler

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

### web.client_web_api.shop.stats.C2WHandler._C2WHandler__cachePrevious

- Kind: method
- Signature: (self, eTime, eType, eData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.stats.C2WHandler", 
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

### web.client_web_api.shop.stats.C2WHandler._C2WHandler__hashedEvent

- Kind: method
- Signature: (webEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.stats.C2WHandler", 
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

### web.client_web_api.shop.stats.C2WHandler._C2WHandler__isDuplicate

- Kind: method
- Signature: (self, eTime, eType, eData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.stats.C2WHandler", 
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

### web.client_web_api.shop.stats.C2WHandler._sendWebEvent

- Kind: method
- Signature: (self, webEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.stats.C2WHandler", 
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

### web.client_web_api.shop.stats.C2WHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.stats.C2WHandler", 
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

### web.client_web_api.shop.stats.C2WHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.stats.C2WHandler", 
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

### web.client_web_api.shop.stats.C2WHandler.preventIdentical

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.shop.stats.C2WHandler"
}

### web.client_web_api.shop.stats.Currency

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

### web.client_web_api.shop.stats.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.stats.Currency", 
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

### web.client_web_api.shop.stats.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.stats.Currency", 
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

### web.client_web_api.shop.stats.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.stats.Currency", 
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

### web.client_web_api.shop.stats.IItemsCache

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

### web.client_web_api.shop.stats.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.shop.stats.IItemsCache"
}

### web.client_web_api.shop.stats.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.stats.IItemsCache", 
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

### web.client_web_api.shop.stats.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.stats.IItemsCache", 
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

### web.client_web_api.shop.stats.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.shop.stats.IItemsCache"
}

### web.client_web_api.shop.stats.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.stats.IItemsCache", 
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

### web.client_web_api.shop.stats.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.stats.IItemsCache", 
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

### web.client_web_api.shop.stats.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.shop.stats.IItemsCache"
}

### web.client_web_api.shop.stats.IWalletController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### web.client_web_api.shop.stats.IWalletController.componentsStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.shop.stats.IWalletController"
}

### web.client_web_api.shop.stats.IWalletController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.shop.stats.IWalletController"
}

### web.client_web_api.shop.stats.IWalletController.isNotAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.shop.stats.IWalletController"
}

### web.client_web_api.shop.stats.IWalletController.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.shop.stats.IWalletController"
}

### web.client_web_api.shop.stats.IWalletController.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.shop.stats.IWalletController"
}

### web.client_web_api.shop.stats.c2w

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

### web.client_web_api.shop.stats.formatBalance

- Kind: function
- Signature: (stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "stats"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/web/common.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.shop.stats.formatWalletCurrencyStatuses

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

### web.client_web_api.shop.stats.g_clientUpdateManager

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

- web.client_web_api.shop.stats.BalanceEventHandler — DECLARES_METHOD → web.client_web_api.shop.stats.BalanceEventHandler._BalanceEventHandler__onBalanceUpdate (Runtime class dictionary)
- web.client_web_api.shop.stats.BalanceEventHandler — DECLARES_METHOD → web.client_web_api.shop.stats.BalanceEventHandler._BalanceEventHandler__onWalletUpdate (Runtime class dictionary)
- web.client_web_api.shop.stats.BalanceEventHandler — DECLARES_METHOD → web.client_web_api.shop.stats.BalanceEventHandler.fini (Runtime class dictionary)
- web.client_web_api.shop.stats.BalanceEventHandler — DECLARES_METHOD → web.client_web_api.shop.stats.BalanceEventHandler.init (Runtime class dictionary)
- web.client_web_api.shop.stats.BalanceEventHandler — INHERITS → web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.shop.stats.C2WHandler — DECLARES_METHOD → web.client_web_api.shop.stats.C2WHandler._C2WHandler__cachePrevious (Runtime class dictionary)
- web.client_web_api.shop.stats.C2WHandler — DECLARES_METHOD → web.client_web_api.shop.stats.C2WHandler._C2WHandler__hashedEvent (Runtime class dictionary)
- web.client_web_api.shop.stats.C2WHandler — DECLARES_METHOD → web.client_web_api.shop.stats.C2WHandler._C2WHandler__isDuplicate (Runtime class dictionary)
- web.client_web_api.shop.stats.C2WHandler — DECLARES_METHOD → web.client_web_api.shop.stats.C2WHandler._sendWebEvent (Runtime class dictionary)
- web.client_web_api.shop.stats.C2WHandler — DECLARES_METHOD → web.client_web_api.shop.stats.C2WHandler.fini (Runtime class dictionary)
- web.client_web_api.shop.stats.C2WHandler — DECLARES_METHOD → web.client_web_api.shop.stats.C2WHandler.init (Runtime class dictionary)
- web.client_web_api.shop.stats.C2WHandler — DECLARES_PROPERTY → web.client_web_api.shop.stats.C2WHandler.preventIdentical (Runtime property descriptor)
- web.client_web_api.shop.stats.C2WHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- web.client_web_api.shop.stats.Currency — DECLARES_METHOD → web.client_web_api.shop.stats.Currency.convertExternal (Runtime class dictionary)
- web.client_web_api.shop.stats.Currency — DECLARES_METHOD → web.client_web_api.shop.stats.Currency.currencyExternalName (Runtime class dictionary)
- web.client_web_api.shop.stats.Currency — DECLARES_METHOD → web.client_web_api.shop.stats.Currency.currencyInternalName (Runtime class dictionary)
- web.client_web_api.shop.stats.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.client_web_api.shop.stats.IItemsCache — DECLARES_METHOD → web.client_web_api.shop.stats.IItemsCache.fini (Runtime class dictionary)
- web.client_web_api.shop.stats.IItemsCache — DECLARES_METHOD → web.client_web_api.shop.stats.IItemsCache.init (Runtime class dictionary)
- web.client_web_api.shop.stats.IItemsCache — DECLARES_METHOD → web.client_web_api.shop.stats.IItemsCache.onDisconnected (Runtime class dictionary)
- web.client_web_api.shop.stats.IItemsCache — DECLARES_METHOD → web.client_web_api.shop.stats.IItemsCache.update (Runtime class dictionary)
- web.client_web_api.shop.stats.IItemsCache — DECLARES_PROPERTY → web.client_web_api.shop.stats.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.client_web_api.shop.stats.IItemsCache — DECLARES_PROPERTY → web.client_web_api.shop.stats.IItemsCache.items (Runtime property descriptor)
- web.client_web_api.shop.stats.IItemsCache — DECLARES_PROPERTY → web.client_web_api.shop.stats.IItemsCache.waitForSync (Runtime property descriptor)
- web.client_web_api.shop.stats.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.client_web_api.shop.stats.IWalletController — DECLARES_PROPERTY → web.client_web_api.shop.stats.IWalletController.componentsStatuses (Runtime property descriptor)
- web.client_web_api.shop.stats.IWalletController — DECLARES_PROPERTY → web.client_web_api.shop.stats.IWalletController.isAvailable (Runtime property descriptor)
- web.client_web_api.shop.stats.IWalletController — DECLARES_PROPERTY → web.client_web_api.shop.stats.IWalletController.isNotAvailable (Runtime property descriptor)
- web.client_web_api.shop.stats.IWalletController — DECLARES_PROPERTY → web.client_web_api.shop.stats.IWalletController.isSyncing (Runtime property descriptor)
- web.client_web_api.shop.stats.IWalletController — DECLARES_PROPERTY → web.client_web_api.shop.stats.IWalletController.status (Runtime property descriptor)
- web.client_web_api.shop.stats.IWalletController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.client_web_api.shop.stats — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- web.client_web_api.shop.stats — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:25Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 33 relationships.
