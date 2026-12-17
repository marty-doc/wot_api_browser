# gui.lobby_state_machine.routable_view runtime API

- Module: gui.lobby_state_machine.routable_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:32Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.lobby_state_machine.routable_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "IRoutableView", 
    "absolute_import", 
    "typing"
  ]
}

### gui.lobby_state_machine.routable_view.IRoutableView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRouterModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lobby_state_machine.routable_view.IRoutableView.getRouterModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.routable_view.IRoutableView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/routable_view.py", 
    "first_line": 11, 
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

- gui.lobby_state_machine.routable_view.IRoutableView — DECLARES_METHOD → gui.lobby_state_machine.routable_view.IRoutableView.getRouterModel (Runtime class dictionary)
- gui.lobby_state_machine.routable_view.IRoutableView — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.routable_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:32Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 3 relationships.
