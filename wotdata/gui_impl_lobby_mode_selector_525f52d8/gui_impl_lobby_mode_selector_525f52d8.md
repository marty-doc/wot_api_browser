# gui.impl.lobby.mode_selector runtime API

- Module: gui.impl.lobby.mode_selector
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T23:00:20Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.impl.lobby.mode_selector

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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
  "callable": true
}

### gui.impl.lobby.mode_selector.getContextMenuHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.mode_selector.getStateMachineRegistrators

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.mode_selector.getViewSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-12T23:00:20Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 7 relationships.
