# frontline.gui.impl.lobby runtime API

- Module: frontline.gui.impl.lobby
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:30Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### frontline.gui.impl.lobby

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "absolute_import", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "hangar_view", 
    "missions", 
    "presenters", 
    "progression_screen_view", 
    "states", 
    "tank_setup", 
    "tooltips", 
    "views"
  ]
}

### frontline.gui.impl.lobby.getBusinessHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.impl.lobby.getContextMenuHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.impl.lobby.getStateMachineRegistrators

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.impl.lobby.getViewSettings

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

- frontline.gui.impl.lobby — IMPORTS → frontline.gui.impl.lobby.hangar_view (Runtime module namespace reference)
- frontline.gui.impl.lobby — IMPORTS → frontline.gui.impl.lobby.missions (Runtime module namespace reference)
- frontline.gui.impl.lobby — IMPORTS → frontline.gui.impl.lobby.presenters (Runtime module namespace reference)
- frontline.gui.impl.lobby — IMPORTS → frontline.gui.impl.lobby.progression_screen_view (Runtime module namespace reference)
- frontline.gui.impl.lobby — IMPORTS → frontline.gui.impl.lobby.states (Runtime module namespace reference)
- frontline.gui.impl.lobby — IMPORTS → frontline.gui.impl.lobby.tank_setup (Runtime module namespace reference)
- frontline.gui.impl.lobby — IMPORTS → frontline.gui.impl.lobby.tooltips (Runtime module namespace reference)
- frontline.gui.impl.lobby — IMPORTS → frontline.gui.impl.lobby.views (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:46Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 8 relationships.
