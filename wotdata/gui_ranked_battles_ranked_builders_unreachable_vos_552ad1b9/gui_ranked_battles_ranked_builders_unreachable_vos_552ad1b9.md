# gui.ranked_battles.ranked_builders.unreachable_vos runtime API

- Module: gui.ranked_battles.ranked_builders.unreachable_vos
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:09Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.ranked_battles.ranked_builders.unreachable_vos

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "R", 
    "backport", 
    "getRankedMainSeasonOnHeader", 
    "getUnreachableVO", 
    "int2roman", 
    "text_styles"
  ]
}

### gui.ranked_battles.ranked_builders.unreachable_vos.getRankedMainSeasonOnHeader

- Kind: function
- Signature: (season, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_builders.unreachable_vos.getUnreachableVO

- Kind: function
- Signature: (season, minLevel, maxLevel, isAvailableForBuy, isAvailableForRestore)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_builders.unreachable_vos.int2roman

- Kind: function
- Signature: (number)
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

- gui.ranked_battles.ranked_builders.unreachable_vos — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.ranked_battles.ranked_builders.unreachable_vos — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:09Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 2 relationships.
