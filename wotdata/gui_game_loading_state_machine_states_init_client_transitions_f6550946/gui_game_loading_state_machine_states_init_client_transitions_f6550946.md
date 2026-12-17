# gui.game_loading.state_machine.states.init_client.transitions runtime API

- Module: gui.game_loading.state_machine.states.init_client.transitions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:21Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### gui.game_loading.state_machine.states.init_client.transitions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "attribute_count": 1, 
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
  "attribute_count": 9, 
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
  "attribute_count": 3, 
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
  "owner_class": "gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "event", 
      "source", 
      "target"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/init_client/transitions.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition._condition

- Kind: method
- Signature: (self, machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "machine"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/init_client/transitions.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingTransition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "machine"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/init_client/transitions.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.transitions.SourceToSingleTargetTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "gui.game_loading.state_machine.states.init_client.transitions.SourceToSingleTargetTransition", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "event", 
      "source", 
      "target"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/transitions.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.transitions.SourceToSingleTargetTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.transitions.SourceToSingleTargetTransition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/transitions.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.transitions.StringEventTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "gui.game_loading.state_machine.states.init_client.transitions.StringEventTransition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/transitions.py", 
    "first_line": 136, 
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

- 2026-12-17T12:09:21Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 14 relationships.
