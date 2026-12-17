# gui.impl.lobby.maps_blacklist runtime API

- Module: gui.impl.lobby.maps_blacklist
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:02Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.impl.lobby.maps_blacklist

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "maps_blacklist_confirm_view", 
    "maps_blacklist_view", 
    "states"
  ]
}

### gui.impl.lobby.maps_blacklist.getBusinessHandlers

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
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/__init__.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.getContextMenuHandlers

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
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/__init__.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.getStateMachineRegistrators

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
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/__init__.py", 
    "first_line": 1, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.getViewSettings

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
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/__init__.py", 
    "first_line": 6, 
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

- gui.impl.lobby.maps_blacklist — IMPORTS → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view (Runtime module namespace reference)
- gui.impl.lobby.maps_blacklist — IMPORTS → gui.impl.lobby.maps_blacklist.maps_blacklist_view (Runtime module namespace reference)
- gui.impl.lobby.maps_blacklist — IMPORTS → gui.impl.lobby.maps_blacklist.states (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:02Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 3 relationships.
