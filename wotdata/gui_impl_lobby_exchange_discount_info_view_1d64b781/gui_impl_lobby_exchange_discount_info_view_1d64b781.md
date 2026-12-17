# gui.impl.lobby.exchange.discount_info_view runtime API

- Module: gui.impl.lobby.exchange.discount_info_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:55Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### gui.impl.lobby.exchange.discount_info_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BaseSubModelViewWithToolTips", 
    "DiscountType", 
    "ExchangeDiscountView", 
    "IExchangeRatesWithDiscountsProvider", 
    "ShowFormat", 
    "dependency", 
    "replaceNoneKwargsModel"
  ]
}

### gui.impl.lobby.exchange.discount_info_view.BaseSubModelViewWithToolTips

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

### gui.impl.lobby.exchange.discount_info_view.BaseSubModelViewWithToolTips.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.BaseSubModelViewWithToolTips", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/components_presenter.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.exchange.discount_info_view.BaseSubModelViewWithToolTips.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.BaseSubModelViewWithToolTips", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/components_presenter.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.exchange.discount_info_view.BaseSubModelViewWithToolTips.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.BaseSubModelViewWithToolTips", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/components_presenter.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.exchange.discount_info_view.DiscountType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LIMITED", 
    "UNLIMITED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ExchangeDiscountView__exchangeRatesProvider", 
    "_ExchangeDiscountView__setDiscountInfo", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_exchangeRate", 
    "_getDiscountInfo", 
    "_removeListeners", 
    "_updateDiscountInfo", 
    "getViewModel", 
    "initialize"
  ], 
  "bases": [
    "gui.impl.common.components_presenter.BaseSubModelViewWithToolTips"
  ]
}

### gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView._ExchangeDiscountView__setDiscountInfo

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/exchange/discount_info_view.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/exchange/discount_info_view.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView._exchangeRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView"
}

### gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView._getDiscountInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/exchange/discount_info_view.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/exchange/discount_info_view.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView._updateDiscountInfo

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/exchange/discount_info_view.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/exchange/discount_info_view.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "exchange", 
    "freeXpTranslation", 
    "get", 
    "goldToCredits"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider.exchange

- Kind: method
- Signature: (self, currency, toCurrency, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currency", 
      "toCurrency", 
      "amount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider.freeXpTranslation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider"
}

### gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider.get

- Kind: method
- Signature: (self, rateType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rateType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider.goldToCredits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider"
}

### gui.impl.lobby.exchange.discount_info_view.ShowFormat

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "COEFFICIENT", 
    "INTEGER", 
    "LIMITED", 
    "TEMPORARY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.exchange.discount_info_view.replaceNoneKwargsModel

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 6, 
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

- gui.impl.lobby.exchange.discount_info_view.BaseSubModelViewWithToolTips — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_view.BaseSubModelViewWithToolTips.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_view.BaseSubModelViewWithToolTips — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_view.BaseSubModelViewWithToolTips.createToolTip (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_view.BaseSubModelViewWithToolTips — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_view.BaseSubModelViewWithToolTips.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_view.BaseSubModelViewWithToolTips — INHERITS → gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_view.DiscountType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView._ExchangeDiscountView__setDiscountInfo (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView._addListeners (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView._getDiscountInfo (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView._updateDiscountInfo (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView.getViewModel (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView.initialize (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView — DECLARES_PROPERTY → gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView._exchangeRate (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView — INHERITS → gui.impl.common.components_presenter.BaseSubModelViewWithToolTips (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_view.ShowFormat — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:55Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 21 relationships.
