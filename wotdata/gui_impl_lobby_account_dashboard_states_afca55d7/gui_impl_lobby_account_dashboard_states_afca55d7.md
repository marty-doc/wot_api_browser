# gui.impl.lobby.account_dashboard.states runtime API

- Module: gui.impl.lobby.account_dashboard.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:53:26Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### gui.impl.lobby.account_dashboard.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AccountDashboardState", 
    "AccountDashboardView", 
    "GuiImplViewLobbyState", 
    "LobbyStateDescription", 
    "R", 
    "ScopeTemplates", 
    "SubScopeSubLayerState", 
    "ViewKey", 
    "backport", 
    "registerStates", 
    "registerTransitions", 
    "typing"
  ]
}

### gui.impl.lobby.account_dashboard.states.AccountDashboardState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### gui.impl.lobby.account_dashboard.states.AccountDashboardState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.states.AccountDashboardState"
}

### gui.impl.lobby.account_dashboard.states.AccountDashboardView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_AccountDashboardView__lobbyContext", 
    "_AccountDashboardView__onClose", 
    "_COMMON_SOUND_SPACE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_features", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "_wotPlusUILogger", 
    "createPopOverContent", 
    "createToolTipContent", 
    "modelDataControllers", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.account_dashboard.states.AccountDashboardView._AccountDashboardView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.states.AccountDashboardView"
}

### gui.impl.lobby.account_dashboard.states.AccountDashboardView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.states.AccountDashboardView"
}

### gui.impl.lobby.account_dashboard.states.AccountDashboardView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.states.AccountDashboardView"
}

### gui.impl.lobby.account_dashboard.states.AccountDashboardView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.states.AccountDashboardView"
}

### gui.impl.lobby.account_dashboard.states.AccountDashboardView.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.states.AccountDashboardView"
}

### gui.impl.lobby.account_dashboard.states.AccountDashboardView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.states.AccountDashboardView"
}

### gui.impl.lobby.account_dashboard.states.AccountDashboardView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.states.AccountDashboardView"
}

### gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState._focusView

- Kind: method
- Signature: (self, view, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState"
}

### gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState"
}

### gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState._getViewLoadParams

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState"
}

### gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState"
}

### gui.impl.lobby.account_dashboard.states.LobbyStateDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "Info"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState"
}

### gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState"
}

### gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState"
}

### gui.impl.lobby.account_dashboard.states.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### gui.impl.lobby.account_dashboard.states.registerStates

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.account_dashboard.states.registerTransitions

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.account_dashboard.states.AccountDashboardState — DECLARES_METHOD → gui.impl.lobby.account_dashboard.states.AccountDashboardState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states.AccountDashboardState — INHERITS → gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.states.AccountDashboardView — DECLARES_METHOD → gui.impl.lobby.account_dashboard.states.AccountDashboardView._AccountDashboardView__onClose (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states.AccountDashboardView — DECLARES_METHOD → gui.impl.lobby.account_dashboard.states.AccountDashboardView._finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states.AccountDashboardView — DECLARES_METHOD → gui.impl.lobby.account_dashboard.states.AccountDashboardView._initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states.AccountDashboardView — DECLARES_METHOD → gui.impl.lobby.account_dashboard.states.AccountDashboardView._onLoading (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states.AccountDashboardView — DECLARES_METHOD → gui.impl.lobby.account_dashboard.states.AccountDashboardView.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states.AccountDashboardView — DECLARES_METHOD → gui.impl.lobby.account_dashboard.states.AccountDashboardView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states.AccountDashboardView — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.states.AccountDashboardView.viewModel (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.states.AccountDashboardView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.states.LobbyStateDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState — DECLARES_METHOD → gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState — DECLARES_METHOD → gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState — DECLARES_METHOD → gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.states.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.states — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.states — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.states — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:53:26Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 24 relationships.
