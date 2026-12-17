# gui.impl.lobby.hangar runtime API

- Module: gui.impl.lobby.hangar
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:21:00Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "absolute_import", 
    "base", 
    "buy_vehicle_view", 
    "dialogs", 
    "easy_tank_equip_state", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "playlists_states", 
    "presenters", 
    "random", 
    "states", 
    "states_registration", 
    "sub_views"
  ]
}

### gui.impl.lobby.hangar.getBusinessHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/__init__.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.getContextMenuHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/__init__.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.getStateMachineRegistrators

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/__init__.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.getViewSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/__init__.py", 
    "first_line": 9, 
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

- gui.impl.lobby.hangar — IMPORTS → gui.impl.lobby.hangar.base (Runtime module namespace reference)
- gui.impl.lobby.hangar — IMPORTS → gui.impl.lobby.hangar.buy_vehicle_view (Runtime module namespace reference)
- gui.impl.lobby.hangar — IMPORTS → gui.impl.lobby.hangar.dialogs (Runtime module namespace reference)
- gui.impl.lobby.hangar — IMPORTS → gui.impl.lobby.hangar.easy_tank_equip_state (Runtime module namespace reference)
- gui.impl.lobby.hangar — IMPORTS → gui.impl.lobby.hangar.playlists_states (Runtime module namespace reference)
- gui.impl.lobby.hangar — IMPORTS → gui.impl.lobby.hangar.presenters (Runtime module namespace reference)
- gui.impl.lobby.hangar — IMPORTS → gui.impl.lobby.hangar.random (Runtime module namespace reference)
- gui.impl.lobby.hangar — IMPORTS → gui.impl.lobby.hangar.states (Runtime module namespace reference)
- gui.impl.lobby.hangar — IMPORTS → gui.impl.lobby.hangar.states_registration (Runtime module namespace reference)
- gui.impl.lobby.hangar — IMPORTS → gui.impl.lobby.hangar.sub_views (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:21:00Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 10 relationships.
