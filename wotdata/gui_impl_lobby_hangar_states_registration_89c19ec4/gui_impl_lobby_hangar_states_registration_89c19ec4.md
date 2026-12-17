# gui.impl.lobby.hangar.states_registration runtime API

- Module: gui.impl.lobby.hangar.states_registration
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:21:44Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.states_registration

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "absolute_import", 
    "hangar", 
    "playlists", 
    "registerStates", 
    "registerTransitions"
  ]
}

### gui.impl.lobby.hangar.states_registration.registerStates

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/states_registration.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.states_registration.registerTransitions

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/states_registration.py", 
    "first_line": 12, 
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

- gui.impl.lobby.hangar.states_registration — IMPORTS → gui.impl.lobby.hangar.playlists_states (Runtime module namespace reference)
- gui.impl.lobby.hangar.states_registration — IMPORTS → gui.impl.lobby.hangar.states (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:21:44Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
