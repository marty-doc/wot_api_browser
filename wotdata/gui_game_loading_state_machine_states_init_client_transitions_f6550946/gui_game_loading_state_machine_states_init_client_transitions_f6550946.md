# gui.game_loading.state_machine.states.init_client.transitions runtime API

- Module: gui.game_loading.state_machine.states.init_client.transitions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:46:25Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### gui.game_loading.state_machine.states.init_client.transitions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ClientLoadingTransition", 
    "GameLoadingStatesEvents", 
    "LogosShownToClientLoadingStubTransition", 
    "LogosShownToClientLoadingTransition", 
    "SourceToSingleTargetTransition", 
    "StringEventTransition", 
    "typing"
  ]
}

### gui.game_loading.state_machine.states.init_client.transitions.ClientLoadingTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_Node__counter"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.StringEventTransition"
  ]
}

### gui.game_loading.state_machine.states.init_client.transitions.GameLoadingStatesEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CLIENT_LOADING", 
    "IDLE", 
    "LOGIN_SCREEN", 
    "LOGOS_SHOWN", 
    "PLAYER_LOADING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_Node__counter", 
    "_apply", 
    "_condition"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition"
  ]
}

### gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition._apply

- Kind: method
- Signature: (self, event, source, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition"
}

### gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition._condition

- Kind: method
- Signature: (self, machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition"
}

### gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_Node__counter", 
    "_condition"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition"
  ]
}

### gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingTransition._condition

- Kind: method
- Signature: (self, machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingTransition"
}

### gui.game_loading.state_machine.states.init_client.transitions.SourceToSingleTargetTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_apply", 
    "execute"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.StringEventTransition"
  ]
}

### gui.game_loading.state_machine.states.init_client.transitions.SourceToSingleTargetTransition._apply

- Kind: method
- Signature: (self, event, source, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.transitions.SourceToSingleTargetTransition"
}

### gui.game_loading.state_machine.states.init_client.transitions.SourceToSingleTargetTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.transitions.SourceToSingleTargetTransition"
}

### gui.game_loading.state_machine.states.init_client.transitions.StringEventTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_Node__counter", 
    "_StringEventTransition__token", 
    "execute"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.BaseTransition"
  ]
}

### gui.game_loading.state_machine.states.init_client.transitions.StringEventTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.transitions.StringEventTransition"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_loading.state_machine.states.init_client.transitions.ClientLoadingTransition — INHERITS → frameworks_common.state_machine.transitions.StringEventTransition (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.transitions.GameLoadingStatesEvents — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.transitions.GameLoadingStatesEvents — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition._apply (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition._condition (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition — INHERITS → gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingTransition — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingTransition._condition (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingTransition — INHERITS → gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.transitions.SourceToSingleTargetTransition — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.transitions.SourceToSingleTargetTransition._apply (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.transitions.SourceToSingleTargetTransition — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.transitions.SourceToSingleTargetTransition.execute (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.transitions.SourceToSingleTargetTransition — INHERITS → frameworks_common.state_machine.transitions.StringEventTransition (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.transitions.StringEventTransition — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.transitions.StringEventTransition.execute (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.transitions.StringEventTransition — INHERITS → frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.transitions — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:46:25Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 14 relationships.
