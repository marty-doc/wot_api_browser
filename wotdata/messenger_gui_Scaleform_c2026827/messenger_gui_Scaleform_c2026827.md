# messenger.gui.Scaleform runtime API

- Module: messenger.gui.Scaleform
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:22Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BTMS_COMMANDS", 
    "FILL_COLORS", 
    "absolute_import", 
    "battle_entry", 
    "channels", 
    "data", 
    "enumerations", 
    "lobby_entry", 
    "meta", 
    "view"
  ]
}

### messenger.gui.Scaleform.FILL_COLORS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BLACK", 
    "BROWN", 
    "GREEN", 
    "RED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.gui.Scaleform.FILL_COLORS — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform — IMPORTS → enumerations (Runtime module namespace reference)
- messenger.gui.Scaleform — IMPORTS → messenger.gui.Scaleform.battle_entry (Runtime module namespace reference)
- messenger.gui.Scaleform — IMPORTS → messenger.gui.Scaleform.channels (Runtime module namespace reference)
- messenger.gui.Scaleform — IMPORTS → messenger.gui.Scaleform.data (Runtime module namespace reference)
- messenger.gui.Scaleform — IMPORTS → messenger.gui.Scaleform.lobby_entry (Runtime module namespace reference)
- messenger.gui.Scaleform — IMPORTS → messenger.gui.Scaleform.meta (Runtime module namespace reference)
- messenger.gui.Scaleform — IMPORTS → messenger.gui.Scaleform.view (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:22Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 8 relationships.
