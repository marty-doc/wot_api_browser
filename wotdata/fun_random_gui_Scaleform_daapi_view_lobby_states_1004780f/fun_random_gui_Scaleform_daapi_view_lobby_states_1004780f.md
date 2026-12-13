# fun_random.gui.Scaleform.daapi.view.lobby.states runtime API

- Module: fun_random.gui.Scaleform.daapi.view.lobby.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:31Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### fun_random.gui.Scaleform.daapi.view.lobby.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "FUNRANDOM_ALIASES", 
    "FunRandomPrimeTimeState", 
    "SFViewLobbyState", 
    "SubScopeSubLayerState", 
    "ViewKey", 
    "absolute_import", 
    "registerStates", 
    "registerTransitions"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.states.FUNRANDOM_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "FUN_POST_BATTLE_RESULTS", 
    "FUN_PROGRESSION", 
    "FUN_RANDOM_ENTRY_POINT", 
    "FUN_RANDOM_HANGAR", 
    "FUN_RANDOM_PRIME_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.states.FunRandomPrimeTimeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.states.SFViewLobbyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getViewLoadCtx", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.states.SFViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.states.SFViewLobbyState"
}

### fun_random.gui.Scaleform.daapi.view.lobby.states.SFViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.states.SFViewLobbyState"
}

### fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState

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

### fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState"
}

### fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState"
}

### fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState"
}

### fun_random.gui.Scaleform.daapi.view.lobby.states.ViewKey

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

### fun_random.gui.Scaleform.daapi.view.lobby.states.registerStates

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.Scaleform.daapi.view.lobby.states.registerTransitions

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

- fun_random.gui.Scaleform.daapi.view.lobby.states.FUNRANDOM_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.states.FunRandomPrimeTimeState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.states.SFViewLobbyState — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.states.SFViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.states.SFViewLobbyState — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.states.SFViewLobbyState._onEntered (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.states.SFViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.states.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:31Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 10 relationships.
