# gui.lobby_state_machine.routable_view runtime API

- Module: gui.lobby_state_machine.routable_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:21Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.lobby_state_machine.routable_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "attribute_count": 5, 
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
  "owner_class": "gui.lobby_state_machine.routable_view.IRoutableView"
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

- 2026-12-13T12:25:21Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 3 relationships.
