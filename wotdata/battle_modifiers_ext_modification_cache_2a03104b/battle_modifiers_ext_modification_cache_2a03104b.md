# battle_modifiers_ext.modification_cache runtime API

- Module: battle_modifiers_ext.modification_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:47Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### battle_modifiers_ext.modification_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "absolute_import", 
    "constants_modifications", 
    "init", 
    "modification_cache", 
    "vehicle_modifications"
  ]
}

### battle_modifiers_ext.modification_cache.init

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

- battle_modifiers_ext.modification_cache — IMPORTS → battle_modifiers_ext.modification_cache.constants_modifications (Runtime module namespace reference)
- battle_modifiers_ext.modification_cache — IMPORTS → battle_modifiers_ext.modification_cache.modification_cache (Runtime module namespace reference)
- battle_modifiers_ext.modification_cache — IMPORTS → battle_modifiers_ext.modification_cache.vehicle_modifications (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:47Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 3 relationships.
