# gui.veh_post_progression.models.purchase runtime API

- Module: gui.veh_post_progression.models.purchase
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:40Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### gui.veh_post_progression.models.purchase

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ExtendedMoney", 
    "IWalletController", 
    "PurchaseCheckResult", 
    "PurchaseProvider", 
    "VALID_CHECK_RESULT", 
    "_ExtCurrency", 
    "_ExtEconomyCode", 
    "_exchangeCredits", 
    "dependency", 
    "isLongDisconnectedFromCenter", 
    "namedtuple"
  ]
}

### gui.veh_post_progression.models.purchase.ExtendedMoney

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "freeXP", 
    "isXPCompound", 
    "toMoneyTuple", 
    "vehXP", 
    "xp"
  ], 
  "bases": [
    "gui.shared.money.Money"
  ]
}

### gui.veh_post_progression.models.purchase.ExtendedMoney.freeXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.purchase.ExtendedMoney"
}

### gui.veh_post_progression.models.purchase.ExtendedMoney.isXPCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.purchase.ExtendedMoney", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/ext_money.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.purchase.ExtendedMoney.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.purchase.ExtendedMoney", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/ext_money.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.purchase.ExtendedMoney.vehXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.purchase.ExtendedMoney"
}

### gui.veh_post_progression.models.purchase.ExtendedMoney.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.purchase.ExtendedMoney"
}

### gui.veh_post_progression.models.purchase.IWalletController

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

### gui.veh_post_progression.models.purchase.IWalletController.componentsStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.purchase.IWalletController"
}

### gui.veh_post_progression.models.purchase.IWalletController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.purchase.IWalletController"
}

### gui.veh_post_progression.models.purchase.IWalletController.isNotAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.purchase.IWalletController"
}

### gui.veh_post_progression.models.purchase.IWalletController.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.purchase.IWalletController"
}

### gui.veh_post_progression.models.purchase.IWalletController.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.purchase.IWalletController"
}

### gui.veh_post_progression.models.purchase.PurchaseCheckResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.veh_post_progression.models.purchase.PurchaseCheckResult"
  ]
}

### gui.veh_post_progression.models.purchase.PurchaseProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EXCHANGE_PROCESSORS", 
    "_PurchaseProvider__wallet", 
    "isEnoughMoney", 
    "mayConsume", 
    "mayConsumeWithExhange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.veh_post_progression.models.purchase.PurchaseProvider.isEnoughMoney

- Kind: method
- Signature: (cls, balance, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.purchase.PurchaseProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "balance", 
      "price"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/purchase.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.purchase.PurchaseProvider.mayConsume

- Kind: method
- Signature: (cls, balance, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.purchase.PurchaseProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "balance", 
      "price"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/purchase.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.purchase.PurchaseProvider.mayConsumeWithExhange

- Kind: method
- Signature: (cls, balance, price, creditsRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.purchase.PurchaseProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "balance", 
      "price", 
      "creditsRate"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/purchase.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.purchase.VALID_CHECK_RESULT

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.veh_post_progression.models.purchase.PurchaseCheckResult"
}

### gui.veh_post_progression.models.purchase._ExtCurrency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "BY_WEIGHT", 
    "FREE_XP", 
    "VEH_XP", 
    "XP"
  ], 
  "bases": [
    "gui.shared.money.Currency"
  ]
}

### gui.veh_post_progression.models.purchase._ExtEconomyCode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "COMPOUND_PRICE", 
    "MOD_PERSISTENT", 
    "MULTI_NOT_EMPTY", 
    "MULTI_NOT_EXISTS", 
    "MULTI_NOT_PURCHASED", 
    "NOT_ENOUGH_CURRENCIES", 
    "NOT_ENOUGH_FREE_XP", 
    "NOT_ENOUGH_VEH_XP", 
    "NOT_ENOUGH_XP", 
    "STEP_LOCKED", 
    "STEP_RECIEVED", 
    "STEP_RESTRICTED", 
    "XP_COMPOUND_PRICE"
  ], 
  "bases": [
    "gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE"
  ]
}

### gui.veh_post_progression.models.purchase._exchangeCredits

- Kind: function
- Signature: (balance, creditsRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "balance", 
      "creditsRate"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/purchase.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.purchase.isLongDisconnectedFromCenter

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
    "filename": "scripts/client/account_helpers/__init__.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.purchase.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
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

- gui.veh_post_progression.models.purchase.ExtendedMoney — DECLARES_METHOD → gui.veh_post_progression.models.purchase.ExtendedMoney.isXPCompound (Runtime class dictionary)
- gui.veh_post_progression.models.purchase.ExtendedMoney — DECLARES_METHOD → gui.veh_post_progression.models.purchase.ExtendedMoney.toMoneyTuple (Runtime class dictionary)
- gui.veh_post_progression.models.purchase.ExtendedMoney — DECLARES_PROPERTY → gui.veh_post_progression.models.purchase.ExtendedMoney.freeXP (Runtime property descriptor)
- gui.veh_post_progression.models.purchase.ExtendedMoney — DECLARES_PROPERTY → gui.veh_post_progression.models.purchase.ExtendedMoney.vehXP (Runtime property descriptor)
- gui.veh_post_progression.models.purchase.ExtendedMoney — DECLARES_PROPERTY → gui.veh_post_progression.models.purchase.ExtendedMoney.xp (Runtime property descriptor)
- gui.veh_post_progression.models.purchase.ExtendedMoney — INHERITS → gui.shared.money.Money (Runtime class __bases__)
- gui.veh_post_progression.models.purchase.IWalletController — DECLARES_PROPERTY → gui.veh_post_progression.models.purchase.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.veh_post_progression.models.purchase.IWalletController — DECLARES_PROPERTY → gui.veh_post_progression.models.purchase.IWalletController.isAvailable (Runtime property descriptor)
- gui.veh_post_progression.models.purchase.IWalletController — DECLARES_PROPERTY → gui.veh_post_progression.models.purchase.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.veh_post_progression.models.purchase.IWalletController — DECLARES_PROPERTY → gui.veh_post_progression.models.purchase.IWalletController.isSyncing (Runtime property descriptor)
- gui.veh_post_progression.models.purchase.IWalletController — DECLARES_PROPERTY → gui.veh_post_progression.models.purchase.IWalletController.status (Runtime property descriptor)
- gui.veh_post_progression.models.purchase.IWalletController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.veh_post_progression.models.purchase.PurchaseCheckResult — INHERITS → gui.veh_post_progression.models.purchase.PurchaseCheckResult (Runtime class __bases__)
- gui.veh_post_progression.models.purchase.PurchaseProvider — DECLARES_METHOD → gui.veh_post_progression.models.purchase.PurchaseProvider.isEnoughMoney (Runtime class dictionary)
- gui.veh_post_progression.models.purchase.PurchaseProvider — DECLARES_METHOD → gui.veh_post_progression.models.purchase.PurchaseProvider.mayConsume (Runtime class dictionary)
- gui.veh_post_progression.models.purchase.PurchaseProvider — DECLARES_METHOD → gui.veh_post_progression.models.purchase.PurchaseProvider.mayConsumeWithExhange (Runtime class dictionary)
- gui.veh_post_progression.models.purchase.PurchaseProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.purchase._ExtCurrency — INHERITS → gui.shared.money.Currency (Runtime class __bases__)
- gui.veh_post_progression.models.purchase._ExtEconomyCode — INHERITS → gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE (Runtime class __bases__)
- gui.veh_post_progression.models.purchase — EXPOSES_RUNTIME_INSTANCE → gui.veh_post_progression.models.purchase.PurchaseCheckResult (Instance found in module global namespace)
- gui.veh_post_progression.models.purchase — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:40Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 21 relationships.
