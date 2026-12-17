# gui.impl.lobby.currency_reserves.states runtime API

- Module: gui.impl.lobby.currency_reserves.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:19Z
- Symbols: 38
- Resources: 0

## Runtime symbols

### gui.impl.lobby.currency_reserves.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CurrencyReservesState", 
    "CurrencyReservesView", 
    "GuiImplViewLobbyState", 
    "LobbyStateDescription", 
    "R", 
    "ScopeTemplates", 
    "SubScopeTopLayerState", 
    "ViewKey", 
    "backport", 
    "registerStates", 
    "registerTransitions", 
    "typing"
  ]
}

### gui.impl.lobby.currency_reserves.states.CurrencyReservesState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

### gui.impl.lobby.currency_reserves.states.CurrencyReservesState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/states.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView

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

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._CurrencyReservesView__onVehiclesSyncCompleted

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView", 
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

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView", 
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

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView", 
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

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView", 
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

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView", 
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

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._isPremiumPlusActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView", 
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

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView", 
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

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView", 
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

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onCreditReserveActionButtonClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView", 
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

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onCreditReserveInfoButtonClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView", 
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

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onGoldReserveActionButtonClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView", 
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

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onGoldReserveInfoButtonClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView", 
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

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView", 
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

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onPiggyBankChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView", 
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

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onPremiumNotify

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView", 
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

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView", 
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

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onWotPlusDataChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView", 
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

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._updateCreditReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView", 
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

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._updateFreeXpReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView", 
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

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._updateGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView", 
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

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._updateTimeToOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView", 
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

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView"
}

### gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_focusView", 
    "_getViewLoadCtx", 
    "_getViewLoadParams", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState._focusView

- Kind: method
- Signature: (self, view, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "view", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState._getViewLoadParams

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.states.LobbyStateDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "Info"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.currency_reserves.states.SubScopeTopLayerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.impl.lobby.currency_reserves.states.SubScopeTopLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.states.SubScopeTopLayerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.states.SubScopeTopLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.states.SubScopeTopLayerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.states.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### gui.impl.lobby.currency_reserves.states.registerStates

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "machine"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/states.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.states.registerTransitions

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "machine"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/states.py", 
    "first_line": 16, 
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

- gui.impl.lobby.currency_reserves.states.CurrencyReservesState — DECLARES_METHOD → gui.impl.lobby.currency_reserves.states.CurrencyReservesState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesState — INHERITS → gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.states.CurrencyReservesView._CurrencyReservesView__onVehiclesSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.states.CurrencyReservesView._finalize (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.states.CurrencyReservesView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.states.CurrencyReservesView._getEvents (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.states.CurrencyReservesView._initialize (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.states.CurrencyReservesView._isPremiumPlusActive (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onClose (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onCreditReserveActionButtonClick (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onCreditReserveInfoButtonClick (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onGoldReserveActionButtonClick (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onGoldReserveInfoButtonClick (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onLoading (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onPiggyBankChanged (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onPremiumNotify (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onWotPlusDataChanged (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.states.CurrencyReservesView._updateCreditReserve (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.states.CurrencyReservesView._updateFreeXpReserve (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.states.CurrencyReservesView._updateGoldReserve (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView — DECLARES_METHOD → gui.impl.lobby.currency_reserves.states.CurrencyReservesView._updateTimeToOpen (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.states.CurrencyReservesView.viewModel (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.states.LobbyStateDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.states.SubScopeTopLayerState — DECLARES_METHOD → gui.impl.lobby.currency_reserves.states.SubScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.SubScopeTopLayerState — DECLARES_METHOD → gui.impl.lobby.currency_reserves.states.SubScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.SubScopeTopLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.states.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.states — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.impl.lobby.currency_reserves.states — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.currency_reserves.states — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:19Z | runtime_introspection | Read-only REPL inventory: 38 symbols and 38 relationships.
