# BattleModifiersPersonalityCommon runtime API

- Module: BattleModifiersPersonalityCommon
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:03Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### BattleModifiersPersonalityCommon

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "absolute_import", 
    "battle_modifiers_ext", 
    "extension_rules", 
    "preInit"
  ]
}

### BattleModifiersPersonalityCommon.preInit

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

- BattleModifiersPersonalityCommon — IMPORTS → battle_modifiers_ext (Runtime module namespace reference)
- BattleModifiersPersonalityCommon — IMPORTS → extension_rules (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:16Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 2 relationships.
