# gui.impl.lobby.crystals_promo.states runtime API

- Module: gui.impl.lobby.crystals_promo.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:16Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crystals_promo.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CrystalsPromoState", 
    "CrystalsPromoView", 
    "GuiImplViewLobbyState", 
    "LobbyStateDescription", 
    "R", 
    "ScopeTemplates", 
    "TopScopeTopLayerState", 
    "TransitionType", 
    "ViewKey", 
    "backport", 
    "registerStates", 
    "registerTransitions", 
    "typing"
  ]
}

### gui.impl.lobby.crystals_promo.states.CrystalsPromoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

### gui.impl.lobby.crystals_promo.states.CrystalsPromoState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.states.CrystalsPromoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crystals_promo/states.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.states.CrystalsPromoState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.states.CrystalsPromoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crystals_promo/states.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.states.CrystalsPromoView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_CrystalsPromoView__appLoader", 
    "_CrystalsPromoView__createConditionModel", 
    "_CrystalsPromoView__fillBattleItemModel", 
    "_CrystalsPromoView__fillBattleTypesByVehicle", 
    "_CrystalsPromoView__goToShopHandler", 
    "_CrystalsPromoView__lobbyContext", 
    "_CrystalsPromoView__onServerSettingsChanged", 
    "_CrystalsPromoView__updateCondition", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crystals_promo.states.CrystalsPromoView._CrystalsPromoView__createConditionModel

- Kind: method
- Signature: (position, win, defeat)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.states.CrystalsPromoView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "position", 
      "win", 
      "defeat"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crystals_promo/crystals_promo_view.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.states.CrystalsPromoView._CrystalsPromoView__fillBattleItemModel

- Kind: method
- Signature: (cls, model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.states.CrystalsPromoView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crystals_promo/crystals_promo_view.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.states.CrystalsPromoView._CrystalsPromoView__fillBattleTypesByVehicle

- Kind: method
- Signature: (self, battleTypes, levelInfo, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.states.CrystalsPromoView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "battleTypes", 
      "levelInfo", 
      "vehicleInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crystals_promo/crystals_promo_view.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.states.CrystalsPromoView._CrystalsPromoView__goToShopHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.states.CrystalsPromoView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crystals_promo/crystals_promo_view.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.states.CrystalsPromoView._CrystalsPromoView__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.states.CrystalsPromoView", 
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

### gui.impl.lobby.crystals_promo.states.CrystalsPromoView._CrystalsPromoView__updateCondition

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.states.CrystalsPromoView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crystals_promo/crystals_promo_view.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.states.CrystalsPromoView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.states.CrystalsPromoView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crystals_promo/crystals_promo_view.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.states.CrystalsPromoView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.states.CrystalsPromoView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crystals_promo/crystals_promo_view.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crystals_promo.states.CrystalsPromoView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.states.CrystalsPromoView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crystals_promo/crystals_promo_view.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crystals_promo.states.CrystalsPromoView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crystals_promo.states.CrystalsPromoView"
}

### gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState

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

### gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState._focusView

- Kind: method
- Signature: (self, view, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState", 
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

### gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState", 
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

### gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState._getViewLoadParams

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState", 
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

### gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState", 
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

### gui.impl.lobby.crystals_promo.states.LobbyStateDescription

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

### gui.impl.lobby.crystals_promo.states.TopScopeTopLayerState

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

### gui.impl.lobby.crystals_promo.states.TopScopeTopLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.states.TopScopeTopLayerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.states.TopScopeTopLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.states.TopScopeTopLayerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.states.TransitionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "EXTERNAL", 
    "INTERNAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.crystals_promo.states.ViewKey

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

### gui.impl.lobby.crystals_promo.states.registerStates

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
    "filename": "scripts/client/gui/impl/lobby/crystals_promo/states.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.states.registerTransitions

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
    "filename": "scripts/client/gui/impl/lobby/crystals_promo/states.py", 
    "first_line": 17, 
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

- gui.impl.lobby.crystals_promo.states.CrystalsPromoState — DECLARES_METHOD → gui.impl.lobby.crystals_promo.states.CrystalsPromoState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.CrystalsPromoState — DECLARES_METHOD → gui.impl.lobby.crystals_promo.states.CrystalsPromoState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.CrystalsPromoState — INHERITS → gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.states.CrystalsPromoView — DECLARES_METHOD → gui.impl.lobby.crystals_promo.states.CrystalsPromoView._CrystalsPromoView__createConditionModel (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.CrystalsPromoView — DECLARES_METHOD → gui.impl.lobby.crystals_promo.states.CrystalsPromoView._CrystalsPromoView__fillBattleItemModel (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.CrystalsPromoView — DECLARES_METHOD → gui.impl.lobby.crystals_promo.states.CrystalsPromoView._CrystalsPromoView__fillBattleTypesByVehicle (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.CrystalsPromoView — DECLARES_METHOD → gui.impl.lobby.crystals_promo.states.CrystalsPromoView._CrystalsPromoView__goToShopHandler (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.CrystalsPromoView — DECLARES_METHOD → gui.impl.lobby.crystals_promo.states.CrystalsPromoView._CrystalsPromoView__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.CrystalsPromoView — DECLARES_METHOD → gui.impl.lobby.crystals_promo.states.CrystalsPromoView._CrystalsPromoView__updateCondition (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.CrystalsPromoView — DECLARES_METHOD → gui.impl.lobby.crystals_promo.states.CrystalsPromoView._finalize (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.CrystalsPromoView — DECLARES_METHOD → gui.impl.lobby.crystals_promo.states.CrystalsPromoView._initialize (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.CrystalsPromoView — DECLARES_METHOD → gui.impl.lobby.crystals_promo.states.CrystalsPromoView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.CrystalsPromoView — DECLARES_PROPERTY → gui.impl.lobby.crystals_promo.states.CrystalsPromoView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crystals_promo.states.CrystalsPromoView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.states.LobbyStateDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.states.TopScopeTopLayerState — DECLARES_METHOD → gui.impl.lobby.crystals_promo.states.TopScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.TopScopeTopLayerState — DECLARES_METHOD → gui.impl.lobby.crystals_promo.states.TopScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.TopScopeTopLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.states.TransitionType — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.states.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.states — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.impl.lobby.crystals_promo.states — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.crystals_promo.states — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:16Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 28 relationships.
