# gui.impl.lobby.account_dashboard runtime API

- Module: gui.impl.lobby.account_dashboard
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:07Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.impl.lobby.account_dashboard

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "account_dashboard_view", 
    "features", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "sound_constants", 
    "states"
  ]
}

### gui.impl.lobby.account_dashboard.getBusinessHandlers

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
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/__init__.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.getContextMenuHandlers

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
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/__init__.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.getStateMachineRegistrators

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
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/__init__.py", 
    "first_line": 1, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.getViewSettings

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
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/__init__.py", 
    "first_line": 10, 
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

- gui.impl.lobby.account_dashboard — IMPORTS → gui.impl.lobby.account_dashboard.account_dashboard_view (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard — IMPORTS → gui.impl.lobby.account_dashboard.features (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard — IMPORTS → gui.impl.lobby.account_dashboard.sound_constants (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard — IMPORTS → gui.impl.lobby.account_dashboard.states (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:07Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
