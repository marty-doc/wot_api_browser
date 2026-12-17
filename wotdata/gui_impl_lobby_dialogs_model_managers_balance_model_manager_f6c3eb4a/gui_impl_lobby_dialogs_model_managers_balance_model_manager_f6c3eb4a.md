# gui.impl.lobby.dialogs.model_managers.balance_model_manager runtime API

- Module: gui.impl.lobby.dialogs.model_managers.balance_model_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:32Z
- Symbols: 75
- Resources: 0

## Runtime symbols

### gui.impl.lobby.dialogs.model_managers.balance_model_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BalanceModelManager", 
    "CONST_CONTAINER", 
    "CommonBalanceContentModel", 
    "Currency", 
    "CurrencyItemModel", 
    "CurrencyStatus", 
    "IGuiLoader", 
    "IItemsCache", 
    "IWalletController", 
    "NumberFormatType", 
    "TOOLTIPS_CONSTANTS", 
    "ValuePrice", 
    "_logger", 
    "constants", 
    "dependency", 
    "g_clientUpdateManager", 
    "logging"
  ]
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_BalanceModelManager__CURRENCY_FORMATTER", 
    "_BalanceModelManager__SPECIAL_TOOLTIPS", 
    "_BalanceModelManager__addCurrency", 
    "_BalanceModelManager__currencyIndexes", 
    "_BalanceModelManager__getCurrencyFormat", 
    "_BalanceModelManager__gui", 
    "_BalanceModelManager__isGoldAutoPurchaseEnabled", 
    "_BalanceModelManager__itemsCache", 
    "_BalanceModelManager__onCurrencyUpdated", 
    "_BalanceModelManager__onFreeXpUpdated", 
    "_BalanceModelManager__onMoneyUpdated", 
    "_BalanceModelManager__onWalletChanged", 
    "_BalanceModelManager__stats", 
    "_BalanceModelManager__viewModel", 
    "_BalanceModelManager__wallet", 
    "start", 
    "stop", 
    "viewModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager._BalanceModelManager__addCurrency

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/model_managers/balance_model_manager.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager._BalanceModelManager__getCurrencyFormat

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/model_managers/balance_model_manager.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager._BalanceModelManager__onCurrencyUpdated

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/model_managers/balance_model_manager.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager._BalanceModelManager__onFreeXpUpdated

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/model_managers/balance_model_manager.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager._BalanceModelManager__onMoneyUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/model_managers/balance_model_manager.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager._BalanceModelManager__onWalletChanged

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/model_managers/balance_model_manager.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager.start

- Kind: method
- Signature: (self, currencies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currencies"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/model_managers/balance_model_manager.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/model_managers/balance_model_manager.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager"
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CommonBalanceContentModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "currency", 
    "getCurrencyType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CommonBalanceContentModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CommonBalanceContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/common_balance_content_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CommonBalanceContentModel.currency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CommonBalanceContentModel"
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CommonBalanceContentModel.getCurrencyType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CommonBalanceContentModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/common_balance_content_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.Currency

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

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.Currency", 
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

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.Currency", 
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

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.Currency", 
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

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getCurrency", 
    "getSpecialTooltip", 
    "getValue", 
    "setCurrency", 
    "setSpecialTooltip", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/currency_item_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel.getCurrency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/currency_item_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel.getSpecialTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/currency_item_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/currency_item_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel.setCurrency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/currency_item_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel.setSpecialTooltip

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/currency_item_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/currency_item_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "AVAILABLE", 
    "IN_PROGRESS", 
    "NOT_AVAILABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader"
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader"
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader"
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader"
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader"
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader"
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader"
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader"
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader"
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache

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

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache"
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache", 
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

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache", 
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

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache"
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache", 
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

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache", 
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

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache"
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController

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

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController.componentsStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController"
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController"
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController.isNotAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController"
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController"
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController"
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.NumberFormatType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "GOLD", 
    "INTEGRAL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 415, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "CREDITS", 
    "CRYSTAL", 
    "CUSTOM", 
    "EXP", 
    "FREE_XP", 
    "GOLD", 
    "_initialize", 
    "getIcon", 
    "getNotEnough", 
    "getType", 
    "getValue", 
    "setIcon", 
    "setNotEnough", 
    "setType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/value_price.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/value_price.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.getNotEnough

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/value_price.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/value_price.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/value_price.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/value_price.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.setNotEnough

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/value_price.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/value_price.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/value_price.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager._logger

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

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.g_clientUpdateManager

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

- gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager._BalanceModelManager__addCurrency (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager._BalanceModelManager__getCurrencyFormat (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager._BalanceModelManager__onCurrencyUpdated (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager._BalanceModelManager__onFreeXpUpdated (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager._BalanceModelManager__onMoneyUpdated (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager._BalanceModelManager__onWalletChanged (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager.start (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager.stop (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager — DECLARES_PROPERTY → gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager.viewModel (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CommonBalanceContentModel — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.CommonBalanceContentModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CommonBalanceContentModel — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.CommonBalanceContentModel.getCurrencyType (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CommonBalanceContentModel — DECLARES_PROPERTY → gui.impl.lobby.dialogs.model_managers.balance_model_manager.CommonBalanceContentModel.currency (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CommonBalanceContentModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel.getCurrency (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel.getSpecialTooltip (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel.getValue (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel.setCurrency (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel.setSpecialTooltip (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel.setValue (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.Currency — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.Currency — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.Currency — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController.isSyncing (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController.status (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.NumberFormatType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.getIcon (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.getNotEnough (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.getType (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.getValue (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.setIcon (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.setNotEnough (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.setType (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice — DECLARES_METHOD → gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.setValue (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager — IMPORTS → constants (Runtime module namespace reference)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:32Z | runtime_introspection | Read-only REPL inventory: 75 symbols and 77 relationships.
