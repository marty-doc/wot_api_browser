# gui.impl.lobby.mode_selector runtime API

- Module: gui.impl.lobby.mode_selector
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:14Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.impl.lobby.mode_selector

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "battle_session_view", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "items", 
    "mode_selector_data_provider", 
    "mode_selector_view", 
    "sound_constants", 
    "states", 
    "tooltips"
  ]
}

### gui.impl.lobby.mode_selector.getBusinessHandlers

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
    "filename": "scripts/client/gui/impl/lobby/mode_selector/__init__.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.getContextMenuHandlers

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
    "filename": "scripts/client/gui/impl/lobby/mode_selector/__init__.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.getStateMachineRegistrators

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
    "filename": "scripts/client/gui/impl/lobby/mode_selector/__init__.py", 
    "first_line": 1, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.getViewSettings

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
    "filename": "scripts/client/gui/impl/lobby/mode_selector/__init__.py", 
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

- gui.impl.lobby.mode_selector — IMPORTS → gui.impl.lobby.mode_selector.battle_session_view (Runtime module namespace reference)
- gui.impl.lobby.mode_selector — IMPORTS → gui.impl.lobby.mode_selector.items (Runtime module namespace reference)
- gui.impl.lobby.mode_selector — IMPORTS → gui.impl.lobby.mode_selector.mode_selector_data_provider (Runtime module namespace reference)
- gui.impl.lobby.mode_selector — IMPORTS → gui.impl.lobby.mode_selector.mode_selector_view (Runtime module namespace reference)
- gui.impl.lobby.mode_selector — IMPORTS → gui.impl.lobby.mode_selector.sound_constants (Runtime module namespace reference)
- gui.impl.lobby.mode_selector — IMPORTS → gui.impl.lobby.mode_selector.states (Runtime module namespace reference)
- gui.impl.lobby.mode_selector — IMPORTS → gui.impl.lobby.mode_selector.tooltips (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:14Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 7 relationships.
