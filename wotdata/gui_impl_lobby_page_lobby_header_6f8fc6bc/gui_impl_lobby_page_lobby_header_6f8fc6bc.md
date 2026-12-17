# gui.impl.lobby.page.lobby_header runtime API

- Module: gui.impl.lobby.page.lobby_header
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:30Z
- Symbols: 164
- Resources: 0

## Runtime symbols

### gui.impl.lobby.page.lobby_header

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "CreditsProvider", 
    "CrystalProvider", 
    "CurrentVehicleFilterComponent", 
    "DefaultModel", 
    "FightStartPresenter", 
    "FreeXpProvider", 
    "GoldProvider", 
    "HeaderStatePresenter", 
    "LobbyHeader", 
    "NavigationPresenter", 
    "PrebattlePresenter", 
    "PremShopPresenter", 
    "R", 
    "ReservesEntryPointPresenter", 
    "UserAccountPresenter", 
    "VehiclesInfoPresenter", 
    "ViewComponent", 
    "WalletPresenter", 
    "WindowLayer", 
    "absolute_import"
  ]
}

### gui.impl.lobby.page.lobby_header.CreditsProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_exchangeRates", 
    "_getEvents", 
    "doAction", 
    "fillModel"
  ], 
  "bases": [
    "gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider"
  ]
}

### gui.impl.lobby.page.lobby_header.CreditsProvider._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.CreditsProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/wallet_presenter.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.CreditsProvider.doAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.CreditsProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/wallet_presenter.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.CreditsProvider.fillModel

- Kind: method
- Signature: (self, currencyModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.CreditsProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currencyModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/wallet_presenter.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.CrystalProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getEvents", 
    "doAction", 
    "fillModel"
  ], 
  "bases": [
    "gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider"
  ]
}

### gui.impl.lobby.page.lobby_header.CrystalProvider._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.CrystalProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/wallet_presenter.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.CrystalProvider.doAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.CrystalProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/wallet_presenter.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.CrystalProvider.fillModel

- Kind: method
- Signature: (self, currencyModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.CrystalProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currencyModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/wallet_presenter.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_CurrentVehicleFilterComponent__createVehiclesDict", 
    "_CurrentVehicleFilterComponent__onVehicleChanged", 
    "_itemsCache", 
    "criteria", 
    "destroy", 
    "initialize", 
    "vehicles"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter"
  ]
}

### gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent._CurrentVehicleFilterComponent__createVehiclesDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/currnet_vehicles_filter_component.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent._CurrentVehicleFilterComponent__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/currnet_vehicles_filter_component.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent"
}

### gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/currnet_vehicles_filter_component.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/currnet_vehicles_filter_component.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent"
}

### gui.impl.lobby.page.lobby_header.DefaultModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getOldStyle", 
    "setOldStyle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.page.lobby_header.DefaultModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.DefaultModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/header/default_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.DefaultModel.getOldStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.DefaultModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/header/default_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.DefaultModel.setOldStyle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.DefaultModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/header/default_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.FightStartPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_FightStartPresenter__createTooltipText", 
    "_FightStartPresenter__hangarGuiCtrl", 
    "_FightStartPresenter__lobbyContext", 
    "_FightStartPresenter__onUpdatePrbControls", 
    "_FightStartPresenter__platoonCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getListeners", 
    "_onFightButtonUpdate", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.impl.lobby.page.lobby_header.FightStartPresenter._FightStartPresenter__createTooltipText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.FightStartPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/fight_start.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.FightStartPresenter._FightStartPresenter__onUpdatePrbControls

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.FightStartPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/fight_start.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.FightStartPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.FightStartPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/fight_start.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.FightStartPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.FightStartPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/fight_start.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.FightStartPresenter._onFightButtonUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.FightStartPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/fight_start.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.FightStartPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.FightStartPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/fight_start.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_header.FightStartPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.lobby_header.FightStartPresenter"
}

### gui.impl.lobby.page.lobby_header.FreeXpProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_exchangeRates", 
    "_getEvents", 
    "doAction", 
    "fillModel"
  ], 
  "bases": [
    "gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider"
  ]
}

### gui.impl.lobby.page.lobby_header.FreeXpProvider._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.FreeXpProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/wallet_presenter.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.FreeXpProvider.doAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.FreeXpProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/wallet_presenter.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.FreeXpProvider.fillModel

- Kind: method
- Signature: (self, currencyModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.FreeXpProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currencyModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/wallet_presenter.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.GoldProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getEvents", 
    "_lobbyContext", 
    "doAction", 
    "fillModel"
  ], 
  "bases": [
    "gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider"
  ]
}

### gui.impl.lobby.page.lobby_header.GoldProvider._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.GoldProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/wallet_presenter.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.GoldProvider.doAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.GoldProvider", 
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

### gui.impl.lobby.page.lobby_header.GoldProvider.fillModel

- Kind: method
- Signature: (self, currencyModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.GoldProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currencyModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/wallet_presenter.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.HeaderStatePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_HeaderStatePresenter__onStateChanged", 
    "_HeaderStatePresenter__processRouteChange", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "getRouterModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.lobby_state_machine.routable_view.IRoutableView"
  ]
}

### gui.impl.lobby.page.lobby_header.HeaderStatePresenter._HeaderStatePresenter__onStateChanged

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.HeaderStatePresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "routeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/header_state_presenter.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.HeaderStatePresenter._HeaderStatePresenter__processRouteChange

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.HeaderStatePresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "routeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/header_state_presenter.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.HeaderStatePresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.HeaderStatePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/header_state_presenter.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.HeaderStatePresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.HeaderStatePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/header_state_presenter.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.HeaderStatePresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.HeaderStatePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/header_state_presenter.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_header.HeaderStatePresenter.getRouterModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.HeaderStatePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/header_state_presenter.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.LobbyHeader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getChildComponents", 
    "_getPopOverLayer", 
    "_onLoading", 
    "setOldStyleViewFlag", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.page.lobby_header.LobbyHeader._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.LobbyHeader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/lobby_header.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.LobbyHeader._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.LobbyHeader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/lobby_header.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.LobbyHeader._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.LobbyHeader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/lobby_header.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.LobbyHeader._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.LobbyHeader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/lobby_header.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_header.LobbyHeader.setOldStyleViewFlag

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.LobbyHeader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/lobby_header.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.LobbyHeader.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.lobby_header.LobbyHeader"
}

### gui.impl.lobby.page.lobby_header.NavigationPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_NavigationPresenter__DESC_TO_BUTTON_TYPE", 
    "_NavigationPresenter__onInfoAction", 
    "_NavigationPresenter__onNavigate", 
    "_NavigationPresenter__processRouteChange", 
    "_NavigationPresenter__routeChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.impl.lobby.page.lobby_header.NavigationPresenter._NavigationPresenter__onInfoAction

- Kind: method
- Signature: (self, infoAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.NavigationPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "infoAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/navigation_presenter.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.NavigationPresenter._NavigationPresenter__onNavigate

- Kind: method
- Signature: (self, navigationAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.NavigationPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "navigationAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/navigation_presenter.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.NavigationPresenter._NavigationPresenter__processRouteChange

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.NavigationPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "routeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/navigation_presenter.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.NavigationPresenter._NavigationPresenter__routeChanged

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.NavigationPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "routeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/navigation_presenter.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.NavigationPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.NavigationPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/navigation_presenter.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.NavigationPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.NavigationPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/navigation_presenter.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.NavigationPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.NavigationPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/navigation_presenter.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_header.PrebattlePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_PrebattlePresenter__connectionMgr", 
    "_PrebattlePresenter__getBattleStatus", 
    "_PrebattlePresenter__lobbyContext", 
    "_PrebattlePresenter__onControlsDisable", 
    "_PrebattlePresenter__onControlsEnable", 
    "_PrebattlePresenter__onSetPrebattleCoolDown", 
    "_PrebattlePresenter__onUpdatePrbControls", 
    "_PrebattlePresenter__platoonCtrl", 
    "_PrebattlePresenter__processMMActiveTestConfirm", 
    "_PrebattlePresenter__setBattleButtonAlwaysOn", 
    "_PrebattlePresenter__setStates", 
    "_PrebattlePresenter__setVehicleInfo", 
    "_PrebattlePresenter__startBattleHandler", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onAction", 
    "_onArenaCreated", 
    "_onLoading", 
    "_onPlatoonMembersUpdate", 
    "_onPrebattleUpdate", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__getBattleStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__onControlsDisable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__onControlsEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__onSetPrebattleCoolDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__onUpdatePrbControls

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__processMMActiveTestConfirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.PrebattlePresenter", 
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

### gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__setBattleButtonAlwaysOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__setStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__setVehicleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__startBattleHandler

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.PrebattlePresenter", 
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

### gui.impl.lobby.page.lobby_header.PrebattlePresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.PrebattlePresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.PrebattlePresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.PrebattlePresenter._onAction

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.PrebattlePresenter._onArenaCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.PrebattlePresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_header.PrebattlePresenter._onPlatoonMembersUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.PrebattlePresenter._onPrebattleUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.PrebattlePresenter.onArenaJoinFailure

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_header.PrebattlePresenter.onDequeued

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_header.PrebattlePresenter.onEnqueueError

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_header.PrebattlePresenter.onEnqueued

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_header.PrebattlePresenter.onKickedFromArena

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_header.PrebattlePresenter.onKickedFromQueue

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_header.PrebattlePresenter.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.PrebattlePresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.lobby_header.PrebattlePresenter"
}

### gui.impl.lobby.page.lobby_header.PremShopPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_PremShopPresenter__loginManager", 
    "_PremShopPresenter__onOpenExternalPremiumShop", 
    "_PremShopPresenter__onPremShopUpdate", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.page.lobby_header.PremShopPresenter._PremShopPresenter__onOpenExternalPremiumShop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.PremShopPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prem_shop_presenter.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.PremShopPresenter._PremShopPresenter__onPremShopUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.PremShopPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prem_shop_presenter.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.PremShopPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.PremShopPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prem_shop_presenter.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.PremShopPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.PremShopPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prem_shop_presenter.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_header.PremShopPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.lobby_header.PremShopPresenter"
}

### gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ReservesEntryPointPresenter__boosters", 
    "_ReservesEntryPointPresenter__goodiesCache", 
    "_ReservesEntryPointPresenter__openBoosterNavigation", 
    "_ReservesEntryPointPresenter__updateClanReserves", 
    "_ReservesEntryPointPresenter__updateModel", 
    "_ReservesEntryPointPresenter__webCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._ReservesEntryPointPresenter__openBoosterNavigation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/reserves_entry_point_presenter.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._ReservesEntryPointPresenter__updateClanReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/reserves_entry_point_presenter.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._ReservesEntryPointPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/reserves_entry_point_presenter.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/reserves_entry_point_presenter.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/reserves_entry_point_presenter.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/reserves_entry_point_presenter.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter"
}

### gui.impl.lobby.page.lobby_header.UserAccountPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_UserAccountPresenter__anonymizerController", 
    "_UserAccountPresenter__badgesController", 
    "_UserAccountPresenter__gameSession", 
    "_UserAccountPresenter__itemsCache", 
    "_UserAccountPresenter__lobbyContext", 
    "_UserAccountPresenter__onOpenAccountDashboard", 
    "_UserAccountPresenter__onOpenPremium", 
    "_UserAccountPresenter__onOpenWotPlus", 
    "_UserAccountPresenter__onPremiumChanged", 
    "_UserAccountPresenter__onUserInfoUpdate", 
    "_UserAccountPresenter__onWotPlusStatusChanged", 
    "_UserAccountPresenter__setBadge", 
    "_UserAccountPresenter__setModelBenefits", 
    "_UserAccountPresenter__setModelBenefitsList", 
    "_UserAccountPresenter__steamRegistrationCtrl", 
    "_UserAccountPresenter__updateAnonymizedState", 
    "_UserAccountPresenter__updateBadgeInfo", 
    "_UserAccountPresenter__updateClanInfo", 
    "_UserAccountPresenter__updatePremiumInfo", 
    "_UserAccountPresenter__updateSteamEmailStatus", 
    "_UserAccountPresenter__updateUserInfo", 
    "_UserAccountPresenter__updateWotPlusInfo", 
    "_UserAccountPresenter__wgnpSteamAccCtrl", 
    "_UserAccountPresenter__wotPlusCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_onConfigModelUpdated", 
    "_onLoading", 
    "_subscribe", 
    "_unsubscribe", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onOpenAccountDashboard

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.UserAccountPresenter", 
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

### gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onOpenPremium

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.UserAccountPresenter", 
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

### gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onOpenWotPlus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.UserAccountPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/user_account_presenter.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onPremiumChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.UserAccountPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/user_account_presenter.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onUserInfoUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.UserAccountPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/user_account_presenter.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onWotPlusStatusChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.UserAccountPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/user_account_presenter.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__setBadge

- Kind: method
- Signature: (setter, badge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.UserAccountPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "setter", 
      "badge"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/user_account_presenter.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__setModelBenefits

- Kind: method
- Signature: (self, getEnabledBonuses, getBenefits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.UserAccountPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "getEnabledBonuses", 
      "getBenefits"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/user_account_presenter.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__setModelBenefitsList

- Kind: method
- Signature: (self, enabledBonuses, benefitsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.UserAccountPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enabledBonuses", 
      "benefitsList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/user_account_presenter.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateAnonymizedState

- Kind: method
- Signature: (self, **_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.UserAccountPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/user_account_presenter.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateBadgeInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.UserAccountPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/page/user_account_presenter.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateClanInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.UserAccountPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/page/user_account_presenter.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updatePremiumInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.UserAccountPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/user_account_presenter.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateSteamEmailStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.UserAccountPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/page/user_account_presenter.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateUserInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.UserAccountPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateWotPlusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.UserAccountPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/user_account_presenter.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.UserAccountPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.UserAccountPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/user_account_presenter.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.UserAccountPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.UserAccountPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/user_account_presenter.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.UserAccountPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.UserAccountPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/user_account_presenter.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.UserAccountPresenter._onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.UserAccountPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gpKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/user_account_presenter.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.UserAccountPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.UserAccountPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/user_account_presenter.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_header.UserAccountPresenter._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.UserAccountPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/user_account_presenter.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.UserAccountPresenter._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.UserAccountPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/user_account_presenter.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.UserAccountPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.lobby_header.UserAccountPresenter"
}

### gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_VehiclesInfoPresenter__customizationService", 
    "_VehiclesInfoPresenter__fillVehicles", 
    "_VehiclesInfoPresenter__onUpdateVehicles", 
    "_VehiclesInfoPresenter__rentalsCtrl", 
    "_VehiclesInfoPresenter__setItem", 
    "_VehiclesInfoPresenter__setupVehicles", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "_toModelItem", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__fillVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__onUpdateVehicles

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__setItem

- Kind: method
- Signature: (self, model, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__setupVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._toModelItem

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter"
}

### gui.impl.lobby.page.lobby_header.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.page.lobby_header.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_header.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_header.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.lobby_header.ViewComponent"
}

### gui.impl.lobby.page.lobby_header.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.lobby_header.ViewComponent"
}

### gui.impl.lobby.page.lobby_header.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.WalletPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_WalletPresenter__onCurrenciesUpdate", 
    "_WalletPresenter__onCurrencyAction", 
    "_WalletPresenter__onCurrencyChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.page.lobby_header.WalletPresenter._WalletPresenter__onCurrenciesUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.WalletPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/wallet_presenter.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.WalletPresenter._WalletPresenter__onCurrencyAction

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.WalletPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/wallet_presenter.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.WalletPresenter._WalletPresenter__onCurrencyChanged

- Kind: method
- Signature: (self, currencyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.WalletPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currencyType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/wallet_presenter.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.WalletPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.WalletPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/wallet_presenter.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.WalletPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.WalletPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/wallet_presenter.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_header.WalletPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_header.WalletPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/wallet_presenter.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_header.WalletPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.lobby_header.WalletPresenter"
}

### gui.impl.lobby.page.lobby_header.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.page.lobby_header.CreditsProvider — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.CreditsProvider._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.CreditsProvider — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.CreditsProvider.doAction (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.CreditsProvider — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.CreditsProvider.fillModel (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.CreditsProvider — INHERITS → gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider (Runtime class __bases__)
- gui.impl.lobby.page.lobby_header.CrystalProvider — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.CrystalProvider._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.CrystalProvider — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.CrystalProvider.doAction (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.CrystalProvider — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.CrystalProvider.fillModel (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.CrystalProvider — INHERITS → gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider (Runtime class __bases__)
- gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent._CurrentVehicleFilterComponent__createVehiclesDict (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent._CurrentVehicleFilterComponent__onVehicleChanged (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent.destroy (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent.initialize (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent — DECLARES_PROPERTY → gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent.criteria (Runtime property descriptor)
- gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent — DECLARES_PROPERTY → gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent.vehicles (Runtime property descriptor)
- gui.impl.lobby.page.lobby_header.CurrentVehicleFilterComponent — INHERITS → gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter (Runtime class __bases__)
- gui.impl.lobby.page.lobby_header.DefaultModel — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.DefaultModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.DefaultModel — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.DefaultModel.getOldStyle (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.DefaultModel — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.DefaultModel.setOldStyle (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.DefaultModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.lobby_header.FightStartPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.FightStartPresenter._FightStartPresenter__createTooltipText (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.FightStartPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.FightStartPresenter._FightStartPresenter__onUpdatePrbControls (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.FightStartPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.FightStartPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.FightStartPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.FightStartPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.FightStartPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.FightStartPresenter._onFightButtonUpdate (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.FightStartPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.FightStartPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.FightStartPresenter — DECLARES_PROPERTY → gui.impl.lobby.page.lobby_header.FightStartPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.lobby_header.FightStartPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.lobby_header.FightStartPresenter — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.page.lobby_header.FreeXpProvider — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.FreeXpProvider._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.FreeXpProvider — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.FreeXpProvider.doAction (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.FreeXpProvider — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.FreeXpProvider.fillModel (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.FreeXpProvider — INHERITS → gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider (Runtime class __bases__)
- gui.impl.lobby.page.lobby_header.GoldProvider — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.GoldProvider._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.GoldProvider — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.GoldProvider.doAction (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.GoldProvider — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.GoldProvider.fillModel (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.GoldProvider — INHERITS → gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider (Runtime class __bases__)
- gui.impl.lobby.page.lobby_header.HeaderStatePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.HeaderStatePresenter._HeaderStatePresenter__onStateChanged (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.HeaderStatePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.HeaderStatePresenter._HeaderStatePresenter__processRouteChange (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.HeaderStatePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.HeaderStatePresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.HeaderStatePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.HeaderStatePresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.HeaderStatePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.HeaderStatePresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.HeaderStatePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.HeaderStatePresenter.getRouterModel (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.HeaderStatePresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.lobby_header.HeaderStatePresenter — INHERITS → gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- gui.impl.lobby.page.lobby_header.LobbyHeader — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.LobbyHeader._finalize (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.LobbyHeader — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.LobbyHeader._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.LobbyHeader — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.LobbyHeader._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.LobbyHeader — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.LobbyHeader._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.LobbyHeader — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.LobbyHeader.setOldStyleViewFlag (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.LobbyHeader — DECLARES_PROPERTY → gui.impl.lobby.page.lobby_header.LobbyHeader.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.lobby_header.LobbyHeader — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.lobby_header.NavigationPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.NavigationPresenter._NavigationPresenter__onInfoAction (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.NavigationPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.NavigationPresenter._NavigationPresenter__onNavigate (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.NavigationPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.NavigationPresenter._NavigationPresenter__processRouteChange (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.NavigationPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.NavigationPresenter._NavigationPresenter__routeChanged (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.NavigationPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.NavigationPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.NavigationPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.NavigationPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.NavigationPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.NavigationPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.NavigationPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.lobby_header.NavigationPresenter — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.page.lobby_header.PrebattlePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__getBattleStatus (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.PrebattlePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__onControlsDisable (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.PrebattlePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__onControlsEnable (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.PrebattlePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__onSetPrebattleCoolDown (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.PrebattlePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__onUpdatePrbControls (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.PrebattlePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__processMMActiveTestConfirm (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.PrebattlePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__setBattleButtonAlwaysOn (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.PrebattlePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__setStates (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.PrebattlePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__setVehicleInfo (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.PrebattlePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.PrebattlePresenter._PrebattlePresenter__startBattleHandler (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.PrebattlePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.PrebattlePresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.PrebattlePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.PrebattlePresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.PrebattlePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.PrebattlePresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.PrebattlePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.PrebattlePresenter._onAction (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.PrebattlePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.PrebattlePresenter._onArenaCreated (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.PrebattlePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.PrebattlePresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.PrebattlePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.PrebattlePresenter._onPlatoonMembersUpdate (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.PrebattlePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.PrebattlePresenter._onPrebattleUpdate (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.PrebattlePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.PrebattlePresenter.onArenaJoinFailure (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.PrebattlePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.PrebattlePresenter.onDequeued (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.PrebattlePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.PrebattlePresenter.onEnqueueError (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.PrebattlePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.PrebattlePresenter.onEnqueued (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.PrebattlePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.PrebattlePresenter.onKickedFromArena (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.PrebattlePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.PrebattlePresenter.onKickedFromQueue (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.PrebattlePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.PrebattlePresenter.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.PrebattlePresenter — DECLARES_PROPERTY → gui.impl.lobby.page.lobby_header.PrebattlePresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.lobby_header.PrebattlePresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.lobby_header.PrebattlePresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.page.lobby_header.PrebattlePresenter — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.impl.lobby.page.lobby_header.PremShopPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.PremShopPresenter._PremShopPresenter__onOpenExternalPremiumShop (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.PremShopPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.PremShopPresenter._PremShopPresenter__onPremShopUpdate (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.PremShopPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.PremShopPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.PremShopPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.PremShopPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.PremShopPresenter — DECLARES_PROPERTY → gui.impl.lobby.page.lobby_header.PremShopPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.lobby_header.PremShopPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._ReservesEntryPointPresenter__openBoosterNavigation (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._ReservesEntryPointPresenter__updateClanReserves (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._ReservesEntryPointPresenter__updateModel (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter — DECLARES_PROPERTY → gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.lobby_header.ReservesEntryPointPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.lobby_header.UserAccountPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onOpenAccountDashboard (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.UserAccountPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onOpenPremium (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.UserAccountPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onOpenWotPlus (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.UserAccountPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onPremiumChanged (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.UserAccountPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onUserInfoUpdate (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.UserAccountPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__onWotPlusStatusChanged (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.UserAccountPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__setBadge (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.UserAccountPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__setModelBenefits (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.UserAccountPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__setModelBenefitsList (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.UserAccountPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateAnonymizedState (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.UserAccountPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateBadgeInfo (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.UserAccountPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateClanInfo (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.UserAccountPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updatePremiumInfo (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.UserAccountPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateSteamEmailStatus (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.UserAccountPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateUserInfo (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.UserAccountPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.UserAccountPresenter._UserAccountPresenter__updateWotPlusInfo (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.UserAccountPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.UserAccountPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.UserAccountPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.UserAccountPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.UserAccountPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.UserAccountPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.UserAccountPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.UserAccountPresenter._onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.UserAccountPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.UserAccountPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.UserAccountPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.UserAccountPresenter._subscribe (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.UserAccountPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.UserAccountPresenter._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.UserAccountPresenter — DECLARES_PROPERTY → gui.impl.lobby.page.lobby_header.UserAccountPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.lobby_header.UserAccountPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__fillVehicles (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__onUpdateVehicles (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__setItem (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__setupVehicles (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter._toModelItem (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter — DECLARES_PROPERTY → gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.lobby_header.VehiclesInfoPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.lobby_header.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.page.lobby_header.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.page.lobby_header.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.page.lobby_header.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.page.lobby_header.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.page.lobby_header.WalletPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.WalletPresenter._WalletPresenter__onCurrenciesUpdate (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.WalletPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.WalletPresenter._WalletPresenter__onCurrencyAction (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.WalletPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.WalletPresenter._WalletPresenter__onCurrencyChanged (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.WalletPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.WalletPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.WalletPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.WalletPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.WalletPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_header.WalletPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.lobby_header.WalletPresenter — DECLARES_PROPERTY → gui.impl.lobby.page.lobby_header.WalletPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.lobby_header.WalletPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.lobby_header.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:30Z | runtime_introspection | Read-only REPL inventory: 164 symbols and 168 relationships.
