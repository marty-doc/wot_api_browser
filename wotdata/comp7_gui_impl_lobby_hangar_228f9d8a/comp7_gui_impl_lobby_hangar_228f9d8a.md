# comp7.gui.impl.lobby.hangar runtime API

- Module: comp7.gui.impl.lobby.hangar
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:57:14Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.hangar

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "absolute_import", 
    "comp7_hangar", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "meta_tab_state", 
    "presenters", 
    "states"
  ]
}

### comp7.gui.impl.lobby.hangar.getBusinessHandlers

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
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/__init__.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.getContextMenuHandlers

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
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/__init__.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.getStateMachineRegistrators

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
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/__init__.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.getViewSettings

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
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/__init__.py", 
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

- comp7.gui.impl.lobby.hangar — IMPORTS → comp7.gui.impl.lobby.hangar.comp7_hangar (Runtime module namespace reference)
- comp7.gui.impl.lobby.hangar — IMPORTS → comp7.gui.impl.lobby.hangar.meta_tab_state (Runtime module namespace reference)
- comp7.gui.impl.lobby.hangar — IMPORTS → comp7.gui.impl.lobby.hangar.presenters (Runtime module namespace reference)
- comp7.gui.impl.lobby.hangar — IMPORTS → comp7.gui.impl.lobby.hangar.states (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:57:14Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
