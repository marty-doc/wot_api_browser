# frontline.gui.Scaleform.daapi.view.lobby runtime API

- Module: frontline.gui.Scaleform.daapi.view.lobby
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:57Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.lobby

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "absolute_import", 
    "battle_queue_provider", 
    "epicBattleTraining", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getViewSettings", 
    "hangar", 
    "header"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.getBusinessHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.lobby.getContextMenuHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.lobby.getViewSettings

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

- frontline.gui.Scaleform.daapi.view.lobby — IMPORTS → frontline.gui.Scaleform.daapi.view.lobby.battle_queue_provider (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.lobby — IMPORTS → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.lobby — IMPORTS → frontline.gui.Scaleform.daapi.view.lobby.hangar (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.lobby — IMPORTS → frontline.gui.Scaleform.daapi.view.lobby.header (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:57Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 4 relationships.
