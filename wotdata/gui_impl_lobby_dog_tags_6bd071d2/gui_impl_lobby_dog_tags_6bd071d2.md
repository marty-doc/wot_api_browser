# gui.impl.lobby.dog_tags runtime API

- Module: gui.impl.lobby.dog_tags
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:36Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.impl.lobby.dog_tags

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "animated_dog_tag_composer", 
    "animated_dog_tags_view", 
    "catalog_animated_dog_tag_tooltip", 
    "dog_tag_composer", 
    "dog_tag_processors", 
    "dog_tags_view", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "ranked_efficiency_tooltip", 
    "states"
  ]
}

### gui.impl.lobby.dog_tags.getBusinessHandlers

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
    "filename": "scripts/client/gui/impl/lobby/dog_tags/__init__.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.getContextMenuHandlers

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
    "filename": "scripts/client/gui/impl/lobby/dog_tags/__init__.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.getStateMachineRegistrators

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
    "filename": "scripts/client/gui/impl/lobby/dog_tags/__init__.py", 
    "first_line": 1, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.getViewSettings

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
    "filename": "scripts/client/gui/impl/lobby/dog_tags/__init__.py", 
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

- gui.impl.lobby.dog_tags — IMPORTS → gui.impl.lobby.dog_tags.animated_dog_tag_composer (Runtime module namespace reference)
- gui.impl.lobby.dog_tags — IMPORTS → gui.impl.lobby.dog_tags.animated_dog_tags_view (Runtime module namespace reference)
- gui.impl.lobby.dog_tags — IMPORTS → gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip (Runtime module namespace reference)
- gui.impl.lobby.dog_tags — IMPORTS → gui.impl.lobby.dog_tags.dog_tag_composer (Runtime module namespace reference)
- gui.impl.lobby.dog_tags — IMPORTS → gui.impl.lobby.dog_tags.dog_tag_processors (Runtime module namespace reference)
- gui.impl.lobby.dog_tags — IMPORTS → gui.impl.lobby.dog_tags.dog_tags_view (Runtime module namespace reference)
- gui.impl.lobby.dog_tags — IMPORTS → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip (Runtime module namespace reference)
- gui.impl.lobby.dog_tags — IMPORTS → gui.impl.lobby.dog_tags.states (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:36Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 8 relationships.
