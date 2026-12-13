# gui.impl.lobby.blueprints.states runtime API

- Module: gui.impl.lobby.blueprints.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:19Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### gui.impl.lobby.blueprints.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BlueprintState", 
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

### gui.impl.lobby.blueprints.states.BlueprintState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "getNavigationDescription", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

### gui.impl.lobby.blueprints.states.BlueprintState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.states.BlueprintState"
}

### gui.impl.lobby.blueprints.states.BlueprintState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.states.BlueprintState"
}

### gui.impl.lobby.blueprints.states.BlueprintState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.states.BlueprintState"
}

### gui.impl.lobby.blueprints.states.BlueprintState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.states.BlueprintState"
}

### gui.impl.lobby.blueprints.states.GuiImplViewLobbyState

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

### gui.impl.lobby.blueprints.states.GuiImplViewLobbyState._focusView

- Kind: method
- Signature: (self, view, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.states.GuiImplViewLobbyState"
}

### gui.impl.lobby.blueprints.states.GuiImplViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.states.GuiImplViewLobbyState"
}

### gui.impl.lobby.blueprints.states.GuiImplViewLobbyState._getViewLoadParams

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.states.GuiImplViewLobbyState"
}

### gui.impl.lobby.blueprints.states.GuiImplViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.states.GuiImplViewLobbyState"
}

### gui.impl.lobby.blueprints.states.LobbyStateDescription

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

### gui.impl.lobby.blueprints.states.SubScopeSubLayerState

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

### gui.impl.lobby.blueprints.states.SubScopeSubLayerState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.states.SubScopeSubLayerState"
}

### gui.impl.lobby.blueprints.states.SubScopeSubLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.states.SubScopeSubLayerState"
}

### gui.impl.lobby.blueprints.states.SubScopeSubLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.states.SubScopeSubLayerState"
}

### gui.impl.lobby.blueprints.states.ViewKey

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

### gui.impl.lobby.blueprints.states.registerStates

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.blueprints.states.registerTransitions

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

- gui.impl.lobby.blueprints.states.BlueprintState — DECLARES_METHOD → gui.impl.lobby.blueprints.states.BlueprintState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.blueprints.states.BlueprintState — DECLARES_METHOD → gui.impl.lobby.blueprints.states.BlueprintState._onEntered (Runtime class dictionary)
- gui.impl.lobby.blueprints.states.BlueprintState — DECLARES_METHOD → gui.impl.lobby.blueprints.states.BlueprintState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.blueprints.states.BlueprintState — DECLARES_METHOD → gui.impl.lobby.blueprints.states.BlueprintState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.blueprints.states.BlueprintState — INHERITS → gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.blueprints.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.blueprints.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- gui.impl.lobby.blueprints.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.blueprints.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.blueprints.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.blueprints.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- gui.impl.lobby.blueprints.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.blueprints.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.blueprints.states.GuiImplViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.blueprints.states.LobbyStateDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.blueprints.states.SubScopeSubLayerState — DECLARES_METHOD → gui.impl.lobby.blueprints.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.blueprints.states.SubScopeSubLayerState — DECLARES_METHOD → gui.impl.lobby.blueprints.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.blueprints.states.SubScopeSubLayerState — DECLARES_METHOD → gui.impl.lobby.blueprints.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.blueprints.states.SubScopeSubLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.blueprints.states.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.impl.lobby.blueprints.states — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.impl.lobby.blueprints.states — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.blueprints.states — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:54:43Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 19 relationships.
