# gui.impl.lobby.common.view_wrappers runtime API

- Module: gui.impl.lobby.common.view_wrappers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:28Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.impl.lobby.common.view_wrappers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "R", 
    "backport", 
    "createBackportTooltipDecorator", 
    "wraps"
  ]
}

### gui.impl.lobby.common.view_wrappers.createBackportTooltipDecorator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/view_wrappers.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.view_wrappers.wraps

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "wrapped", 
      "assigned", 
      "updated"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/Lib/functools.py", 
    "first_line": 39, 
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

- gui.impl.lobby.common.view_wrappers — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:28Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 1 relationships.
