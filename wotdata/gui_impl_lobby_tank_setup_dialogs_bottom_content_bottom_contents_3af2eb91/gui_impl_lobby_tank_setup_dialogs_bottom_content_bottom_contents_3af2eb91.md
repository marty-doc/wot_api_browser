# gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents runtime API

- Module: gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:35Z
- Symbols: 83
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AmmunitionBuyBottomContent", 
    "BaseDealPanel", 
    "BaseSubModelView", 
    "BuyPriceModelBuilder", 
    "IItemsCache", 
    "Money", 
    "NeedRepairBottomContent", 
    "PriceBottomContent", 
    "VehicleAutoRepairProcessor", 
    "canBuyWithGoldExchange", 
    "decorators", 
    "dependency"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "onLoading", 
    "update"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/bottom_content/bottom_contents.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/bottom_content/bottom_contents.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_IN_STORAGE", 
    "_MONEY", 
    "_ON_VEHICLE_IN_SETUP", 
    "_itemsCache", 
    "_updateDisabled", 
    "addItem", 
    "removeItem", 
    "updateAutoRenewalState", 
    "updateDealPanelPrice"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel._updateDisabled

- Kind: method
- Signature: (cls, prices, dealPanelModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prices", 
      "dealPanelModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/base.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel.addItem

- Kind: method
- Signature: (cls, vehicle, item, prices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "item", 
      "prices"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/base.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel.removeItem

- Kind: method
- Signature: (cls, item, prices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "item", 
      "prices"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/base.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel.updateAutoRenewalState

- Kind: method
- Signature: (cls, interactor, dealPanelModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "interactor", 
      "dealPanelModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/base.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel.updateDealPanelPrice

- Kind: method
- Signature: (cls, vehicle, items, dealPanelModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "items", 
      "dealPanelModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/base.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_isLoaded", 
    "_removeListeners", 
    "_viewModel", 
    "finalize", 
    "initialize", 
    "isLoaded", 
    "onLoading", 
    "update"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic", 
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.isLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_createPriceItemModel", 
    "_itemsCache", 
    "fillPriceItemModel", 
    "fillPriceModel"
  ], 
  "bases": [
    "gui.impl.wrappers.user_compound_price_model.PriceModelBuilder"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder._createPriceItemModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "value", 
      "balance", 
      "checkBalanceAvailability"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_compound_price_model.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder.fillPriceItemModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "array", 
      "price", 
      "balance", 
      "checkBalanceAvailability"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_compound_price_model.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder.fillPriceModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "cls", 
      "priceModel", 
      "price", 
      "action", 
      "defPrice", 
      "checkBalanceAvailability", 
      "priceID", 
      "balance"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_compound_price_model.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache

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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money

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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_NeedRepairBottomContent__updateAutoRepair", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_removeListeners", 
    "processAutoRepair", 
    "update"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent._NeedRepairBottomContent__updateAutoRepair

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/bottom_content/bottom_contents.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/bottom_content/bottom_contents.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/bottom_content/bottom_contents.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent.processAutoRepair

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "defPrice"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/bottom_content/bottom_contents.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_PriceBottomContent__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "onLoading", 
    "update"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/bottom_content/bottom_contents.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "defPrice"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/bottom_content/bottom_contents.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.VehicleAutoRepairProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.canBuyWithGoldExchange

- Kind: function
- Signature: (price, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "price", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 86, 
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

- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent — INHERITS → gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel._updateDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel.addItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel.removeItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel.updateAutoRenewalState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel.updateDealPanelPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.isLoaded (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder._createPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder.fillPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder.fillPriceModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder — INHERITS → gui.impl.wrappers.user_compound_price_model.PriceModelBuilder (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money._Money__convert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money._copy (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money._setValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.apply (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.copy (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.exchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.extractMoneyDict (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.get (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getCurrency (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getNegative (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getPositive (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getSetCurrencies (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getShortage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getSignValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.hasMoney (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.isCompound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.isCurrencyDefined (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.isDefined (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.isSet (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.items (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.iterallitems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.iteritems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.makeFrom (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.makeMoney (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.replace (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.replaceAll (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toAbs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toDict (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toDictsList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toNonNegative (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toSignDict (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.bpcoin (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.credits (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.crystal (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.currencies (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.equipCoin (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.eventCoin (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.gold (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent._NeedRepairBottomContent__updateAutoRepair (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent.processAutoRepair (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent — INHERITS → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent — INHERITS → gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.VehicleAutoRepairProcessor — INHERITS → gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:35Z | runtime_introspection | Read-only REPL inventory: 83 symbols and 84 relationships.
