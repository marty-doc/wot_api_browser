# gui.impl.lobby.dialogs.contents.exchange_content runtime API

- Module: gui.impl.lobby.dialogs.contents.exchange_content
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:28Z
- Symbols: 104
- Resources: 0

## Runtime symbols

### gui.impl.lobby.dialogs.contents.exchange_content

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "Currency", 
    "CurrencyType", 
    "DiscountInfoTooltip", 
    "EVENT_BUS_SCOPE", 
    "Enum", 
    "ExchangeContent", 
    "ExchangeContentResult", 
    "ExchangeDiscountView", 
    "ExchangeMoneyInfo", 
    "ExchangePanelModel", 
    "Exchanger", 
    "IItemsCache", 
    "IWalletController", 
    "LimitedDiscountInfoTooltip", 
    "PriceItemModel", 
    "R", 
    "SystemMessages", 
    "_logger", 
    "adisp_async", 
    "adisp_process", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "getCurrencyValueFromType", 
    "getCurrentTime", 
    "getDiscountsRequiredForExchange", 
    "getRateNameFromCurrencies", 
    "handleAndRoundStepperInput", 
    "handleUserValuesInput", 
    "logging", 
    "replaceNoneKwargsModel", 
    "showAllPersonalDiscountsWindow"
  ]
}

### gui.impl.lobby.dialogs.contents.exchange_content.Currency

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

### gui.impl.lobby.dialogs.contents.exchange_content.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.Currency", 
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

### gui.impl.lobby.dialogs.contents.exchange_content.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.Currency", 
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

### gui.impl.lobby.dialogs.contents.exchange_content.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.Currency", 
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

### gui.impl.lobby.dialogs.contents.exchange_content.CurrencyType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CREDITS", 
    "CRYSTAL", 
    "FREEXP", 
    "GOLD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_DiscountInfoTooltip__exchangeRateProvider", 
    "_DiscountInfoTooltip__updateData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "_update", 
    "commonRate", 
    "defaultRate", 
    "discount", 
    "exchangeRate", 
    "personalDiscountRate", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip._DiscountInfoTooltip__updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/exchange/discount_info_tooltip.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/exchange/discount_info_tooltip.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/exchange/discount_info_tooltip.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip._update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip", 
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

### gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip.commonRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip"
}

### gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip.defaultRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip"
}

### gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip.discount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip"
}

### gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip.exchangeRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip"
}

### gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip.personalDiscountRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip"
}

### gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip"
}

### gui.impl.lobby.dialogs.contents.exchange_content.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dialogs.contents.exchange_content.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dialogs.contents.exchange_content.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ExchangeContent__fillItemsModel", 
    "_ExchangeContent__fillRateModel", 
    "_ExchangeContent__onOpenAllDiscountsWindow", 
    "_ExchangeContent__onSelectedAmountChanged", 
    "_ExchangeContent__updateTooltipInformation", 
    "_ExchangeContent__validateCount", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_getAvailableGoldAmount", 
    "_removeListeners", 
    "_updateDiscountInfo", 
    "createToolTipContent", 
    "exchange", 
    "onLoading", 
    "update"
  ], 
  "bases": [
    "gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView"
  ]
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._ExchangeContent__fillItemsModel

- Kind: method
- Signature: (self, fromItemCount, toItemCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fromItemCount", 
      "toItemCount"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._ExchangeContent__fillRateModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._ExchangeContent__onOpenAllDiscountsWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._ExchangeContent__onSelectedAmountChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._ExchangeContent__updateTooltipInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._ExchangeContent__validateCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._getAvailableGoldAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._updateDiscountInfo

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent", 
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

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent.exchange

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent", 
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

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "needItem"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContentResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "INVALID_VALUE", 
    "IS_OK", 
    "SERVER_ERROR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView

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

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView._ExchangeDiscountView__setDiscountInfo

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView", 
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

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView", 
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

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView._exchangeRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView"
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView._getDiscountInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView", 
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

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView", 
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

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView._updateDiscountInfo

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView", 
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

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView", 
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

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView", 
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

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ExchangeMoneyInfo__itemsCache", 
    "_ExchangeMoneyInfo__walletController", 
    "getMaxCount", 
    "getType", 
    "isAvailable", 
    "isEnough", 
    "updateItemModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo.getMaxCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo.isEnough

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo.updateItemModel

- Kind: method
- Signature: (self, viewModel, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "count"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "exchangeRate", 
    "fromItem", 
    "getExchangeRateType", 
    "getFromItemType", 
    "getToItemType", 
    "toItem"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/exchange_panel_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel.exchangeRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel"
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel.fromItem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel"
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel.getExchangeRateType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/exchange_panel_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel.getFromItemType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/exchange_panel_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel.getToItemType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/exchange_panel_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel.toItem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel"
}

### gui.impl.lobby.dialogs.contents.exchange_content.Exchanger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_Exchanger__fromItemType", 
    "_Exchanger__submitter", 
    "_Exchanger__toItemType", 
    "calculateFromItemCount", 
    "calculateToItemCount", 
    "getCurrentRate", 
    "getDefaultRate", 
    "onUpdated", 
    "tryExchange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dialogs.contents.exchange_content.Exchanger.calculateFromItemCount

- Kind: method
- Signature: (self, toItemCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.Exchanger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "toItemCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/exchanger.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.Exchanger.calculateToItemCount

- Kind: method
- Signature: (self, fromItemCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.Exchanger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromItemCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/exchanger.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.Exchanger.getCurrentRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.Exchanger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/exchanger.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.Exchanger.getDefaultRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.Exchanger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/exchanger.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.Exchanger.tryExchange

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.Exchanger", 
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

### gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache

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

### gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache"
}

### gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache", 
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

### gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache", 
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

### gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache"
}

### gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache", 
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

### gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache", 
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

### gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache"
}

### gui.impl.lobby.dialogs.contents.exchange_content.IWalletController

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

### gui.impl.lobby.dialogs.contents.exchange_content.IWalletController.componentsStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.IWalletController"
}

### gui.impl.lobby.dialogs.contents.exchange_content.IWalletController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.IWalletController"
}

### gui.impl.lobby.dialogs.contents.exchange_content.IWalletController.isNotAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.IWalletController"
}

### gui.impl.lobby.dialogs.contents.exchange_content.IWalletController.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.IWalletController"
}

### gui.impl.lobby.dialogs.contents.exchange_content.IWalletController.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.IWalletController"
}

### gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_LimitedDiscountInfoTooltip__updateSelectedAmount", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getListeners", 
    "_update", 
    "commonRate", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip"
  ]
}

### gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip._LimitedDiscountInfoTooltip__updateSelectedAmount

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/exchange/discount_info_tooltip.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/exchange/discount_info_tooltip.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip._update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip", 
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

### gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip.commonRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip"
}

### gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip"
}

### gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIsEnough", 
    "getName", 
    "getValue", 
    "setIsEnough", 
    "setName", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/price_item_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel.getIsEnough

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/price_item_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/price_item_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/price_item_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel.setIsEnough

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/price_item_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/price_item_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/price_item_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content._logger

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

### gui.impl.lobby.dialogs.contents.exchange_content.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.getCurrencyValueFromType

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

### gui.impl.lobby.dialogs.contents.exchange_content.getCurrentTime

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.getDiscountsRequiredForExchange

- Kind: function
- Signature: (discounts, goldExchangeAmount, currentTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "discounts", 
      "goldExchangeAmount", 
      "currentTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/exchange/personal_discounts_helper.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.getRateNameFromCurrencies

- Kind: function
- Signature: (currencies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "currencies"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/exchange/exchange_rates_helper.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.handleAndRoundStepperInput

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "params", 
      "exchangeRate", 
      "validateGold"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/exchange/exchange_rates_helper.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.exchange_content.handleUserValuesInput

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

### gui.impl.lobby.dialogs.contents.exchange_content.replaceNoneKwargsModel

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

### gui.impl.lobby.dialogs.contents.exchange_content.showAllPersonalDiscountsWindow

- Kind: function
- Signature: (exchangeRateType, selectedValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "exchangeRateType", 
      "selectedValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/exchange/exchange_rates_helper.py", 
    "first_line": 235, 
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

- gui.impl.lobby.dialogs.contents.exchange_content.CurrencyType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content.Currency — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.Currency — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.Currency — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip._DiscountInfoTooltip__updateData (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip._getEvents (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip._update (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip.commonRate (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip.defaultRate (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip.discount (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip.exchangeRate (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip.personalDiscountRate (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content.Enum — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.Enum._convert (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContentResult — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._ExchangeContent__fillItemsModel (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._ExchangeContent__fillRateModel (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._ExchangeContent__onOpenAllDiscountsWindow (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._ExchangeContent__onSelectedAmountChanged (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._ExchangeContent__updateTooltipInformation (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._ExchangeContent__validateCount (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._addListeners (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._getAvailableGoldAmount (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._removeListeners (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._updateDiscountInfo (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent.exchange (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent.onLoading (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent.update (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent — INHERITS → gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView._ExchangeDiscountView__setDiscountInfo (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView._addListeners (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView._getDiscountInfo (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView._updateDiscountInfo (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView.getViewModel (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView.initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView._exchangeRate (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView — INHERITS → gui.impl.common.components_presenter.BaseSubModelViewWithToolTips (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo.getMaxCount (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo.getType (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo.isAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo.isEnough (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo.updateItemModel (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel.getExchangeRateType (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel.getFromItemType (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel.getToItemType (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel.exchangeRate (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel.fromItem (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel.toItem (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content.Exchanger — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.Exchanger.calculateFromItemCount (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.Exchanger — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.Exchanger.calculateToItemCount (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.Exchanger — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.Exchanger.getCurrentRate (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.Exchanger — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.Exchanger.getDefaultRate (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.Exchanger — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.Exchanger.tryExchange (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.Exchanger — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.exchange_content.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.exchange_content.IWalletController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.exchange_content.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.exchange_content.IWalletController.isSyncing (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.exchange_content.IWalletController.status (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.IWalletController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip._LimitedDiscountInfoTooltip__updateSelectedAmount (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip._getListeners (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip._update (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip.commonRate (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip — INHERITS → gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel.getIsEnough (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel.getName (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel.getValue (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel.setIsEnough (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel.setName (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel.setValue (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.dialogs.contents.exchange_content — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.impl.lobby.dialogs.contents.exchange_content — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.dialogs.contents.exchange_content — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.dialogs.contents.exchange_content — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:28Z | runtime_introspection | Read-only REPL inventory: 104 symbols and 97 relationships.
