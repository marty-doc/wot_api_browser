# gui.impl.lobby.currency_reserves.currency_reserves_view runtime API

- Module: gui.impl.lobby.currency_reserves.currency_reserves_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:17Z
- Symbols: 190
- Resources: 0

## Runtime symbols

### gui.impl.lobby.currency_reserves.currency_reserves_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "CREDITS_THRESHOLD", 
    "CREDITS_VALUE_KEY", 
    "CurrencyEnum", 
    "CurrencyReservesView", 
    "CurrencyReservesViewModel", 
    "FREE_XP_THRESHOLD", 
    "FREE_XP_VALUE_KEY", 
    "IGameSessionController", 
    "IItemsCache", 
    "ILobbyContext", 
    "IWotPlusController", 
    "PREMIUM_TYPE", 
    "PiggyBankConstants", 
    "PremiumConfigs", 
    "RS_TIER", 
    "ReservesKeys", 
    "VIEW_ALIAS", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "WotPlusInfoPageSource", 
    "WotPlusReservesLogger", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "getBuyPremiumUrl", 
    "getDeltaTimeHelper", 
    "getFreeXpEarningVehicles", 
    "getLobbyStateMachine", 
    "getMaxGoldReserveCapacityFromAllTiers", 
    "getWotPlusShopUrl", 
    "logging", 
    "renewableSubscriptionsConfigSchema", 
    "serverSettingsChangeListener", 
    "showShop", 
    "showTankPremiumAboutPage", 
    "showWotPlusInfoPage", 
    "typing"
  ]
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CREDITS_THRESHOLD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CREDITS_VALUE_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CREDITS", 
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

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_CurrencyReservesView__onVehiclesSyncCompleted", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_gameSession", 
    "_getCallbacks", 
    "_getEvents", 
    "_initialize", 
    "_isPremiumPlusActive", 
    "_itemsCache", 
    "_lobbyContext", 
    "_onClose", 
    "_onConfigModelUpdated", 
    "_onCreditReserveActionButtonClick", 
    "_onCreditReserveInfoButtonClick", 
    "_onGoldReserveActionButtonClick", 
    "_onGoldReserveInfoButtonClick", 
    "_onLoading", 
    "_onPiggyBankChanged", 
    "_onPremiumNotify", 
    "_onServerSettingsChange", 
    "_onWotPlusDataChanged", 
    "_updateCreditReserve", 
    "_updateFreeXpReserve", 
    "_updateGoldReserve", 
    "_updateTimeToOpen", 
    "_wotPlusCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._CurrencyReservesView__onVehiclesSyncCompleted

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/currency_reserves_view.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/currency_reserves_view.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/currency_reserves_view.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/currency_reserves_view.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/currency_reserves_view.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._isPremiumPlusActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/currency_reserves_view.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/currency_reserves_view.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gpKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/currency_reserves_view.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onCreditReserveActionButtonClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/currency_reserves_view.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onCreditReserveInfoButtonClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/currency_reserves_view.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onGoldReserveActionButtonClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/currency_reserves_view.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onGoldReserveInfoButtonClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/currency_reserves_view.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "highlightedComponentId", 
      "makeTopView"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/currency_reserves_view.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onPiggyBankChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/currency_reserves_view.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onPremiumNotify

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/currency_reserves_view.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onWotPlusDataChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/currency_reserves_view.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._updateCreditReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/currency_reserves_view.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._updateFreeXpReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/currency_reserves_view.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._updateGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/currency_reserves_view.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._updateTimeToOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/currency_reserves_view.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "creditReserve", 
    "freeXpReserve", 
    "getCreditReserveType", 
    "getFreeXpReserveType", 
    "getGoldReserveType", 
    "getTimeToOpen", 
    "goldReserve", 
    "onClose", 
    "setTimeToOpen"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/currency_reserves/currency_reserves_view_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.creditReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.freeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.getCreditReserveType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/currency_reserves/currency_reserves_view_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.getFreeXpReserveType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/currency_reserves/currency_reserves_view_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.getGoldReserveType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/currency_reserves/currency_reserves_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.getTimeToOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/currency_reserves/currency_reserves_view_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.goldReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.setTimeToOpen

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/currency_reserves/currency_reserves_view_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.FREE_XP_THRESHOLD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.FREE_XP_VALUE_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.battlesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.getCurfewBlockTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.getDailyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.getKickAtTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.getParentControlNotificationMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.getWeeklyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.incBattlesCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.isAdult

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.isParentControlActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.isParentControlEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.isPlayTimeBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.isPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.isSessionStartedThisDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.lastBanMsg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.privateMessagesRestrictionReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.sessionDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.sessionStartedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache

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

### gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache", 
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

### gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache", 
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

### gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache", 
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

### gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache", 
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

### gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "expirySecondsInFuture"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "device"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "orderSets"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.PREMIUM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AFFECTING_TYPES", 
    "AFFECTING_TYPES_SET", 
    "ANY", 
    "BASIC", 
    "NONE", 
    "PLUS", 
    "TYPES_SORTED", 
    "VIP", 
    "activePremium", 
    "initialData"
  ], 
  "bases": []
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.PREMIUM_TYPE.activePremium

- Kind: method
- Signature: (cls, premMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.PREMIUM_TYPE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "premMask"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 1488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.PREMIUM_TYPE.initialData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.PREMIUM_TYPE", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 1496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.PiggyBankConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "FREE_XP_MAX_AMOUNT", 
    "MAX_AMOUNT", 
    "OPEN_SOON_THRESHOLD_DEFAULT", 
    "PIGGY_BANK", 
    "SMASH_MAX_DELAY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.PremiumConfigs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DAILY_BONUS", 
    "IS_PREFERRED_MAPS_ENABLED", 
    "PIGGY_BANK", 
    "PREFERRED_MAPS", 
    "PREM_QUESTS", 
    "PREM_SQUAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.RS_TIER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ReservesKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CREDITS_ACTIVATE", 
    "CREDITS_INFO", 
    "GOLD_ACTIVATE", 
    "GOLD_INFO", 
    "INFO_TOOLTIP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusInfoPageSource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "GOLD_RESERVES", 
    "REWARD_SCREEN", 
    "SHOP", 
    "SUBSCRIPTION_PAGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusReservesLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "logClickEvent", 
    "onViewFinalize"
  ], 
  "bases": [
    "uilogging.wot_plus.loggers.WotPlusViewCloseLogger", 
    "uilogging.wot_plus.loggers.SubscriptionsStateMixin"
  ]
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusReservesLogger.logClickEvent

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusReservesLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/wot_plus/loggers.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusReservesLogger.onViewFinalize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusReservesLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemState"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/uilogging/wot_plus/loggers.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view._logger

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

### gui.impl.lobby.currency_reserves.currency_reserves_view.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.getBuyPremiumUrl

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/browser/shop_helpers.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.getDeltaTimeHelper

- Kind: function
- Signature: (config, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "config", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/helpers.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.getFreeXpEarningVehicles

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

### gui.impl.lobby.currency_reserves.currency_reserves_view.getLobbyStateMachine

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
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.getMaxGoldReserveCapacityFromAllTiers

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

### gui.impl.lobby.currency_reserves.currency_reserves_view.getWotPlusShopUrl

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/browser/shop_helpers.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.renewableSubscriptionsConfigSchema

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "renewable_subscription_common.schema._SubscriptionFeaturesSchema"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.serverSettingsChangeListener

- Kind: function
- Signature: (*configKeys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3227, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.showShop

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
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.showTankPremiumAboutPage

- Kind: function
- Signature: (alias=overlayBrowserView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "overlayBrowserView"
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 1345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.showWotPlusInfoPage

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
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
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

- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.getCreditReserveType (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.getFreeXpReserveType (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.getGoldReserveType (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.getTimeToOpen (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.setTimeToOpen (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.creditReserve (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.freeXpReserve (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.goldReserve (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._CurrencyReservesView__onVehiclesSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._finalize (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._getEvents (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._initialize (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._isPremiumPlusActive (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onClose (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onCreditReserveActionButtonClick (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onCreditReserveInfoButtonClick (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onGoldReserveActionButtonClick (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onGoldReserveInfoButtonClick (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onLoading (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onPiggyBankChanged (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onPremiumNotify (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onWotPlusDataChanged (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._updateCreditReserve (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._updateFreeXpReserve (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._updateGoldReserve (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._updateTimeToOpen (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView.viewModel (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.isAdult (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.PREMIUM_TYPE — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.PREMIUM_TYPE — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.PiggyBankConstants — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.PremiumConfigs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ReservesKeys — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusInfoPageSource — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusReservesLogger — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusReservesLogger.logClickEvent (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusReservesLogger — DECLARES_METHOD → gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusReservesLogger.onViewFinalize (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusReservesLogger — INHERITS → uilogging.wot_plus.loggers.SubscriptionsStateMixin (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusReservesLogger — INHERITS → uilogging.wot_plus.loggers.WotPlusViewCloseLogger (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.currency_reserves.currency_reserves_view — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.currency_reserves.currency_reserves_view — EXPOSES_RUNTIME_INSTANCE → renewable_subscription_common.schema._SubscriptionFeaturesSchema (Instance found in module global namespace)
- gui.impl.lobby.currency_reserves.currency_reserves_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.currency_reserves.currency_reserves_view — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.currency_reserves.currency_reserves_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:17Z | runtime_introspection | Read-only REPL inventory: 190 symbols and 179 relationships.
