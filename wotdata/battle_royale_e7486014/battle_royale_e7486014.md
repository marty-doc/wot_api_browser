# battle_royale runtime API

- Module: battle_royale
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:49Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### battle_royale

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "SM_TYPES", 
    "SYS_MESSAGE_TYPE", 
    "abilities", 
    "absolute_import", 
    "cgf_components", 
    "gui", 
    "initProgression", 
    "input_profiles", 
    "mechanics", 
    "messenger", 
    "notification", 
    "registerSystemMessagesTypes", 
    "skeletons"
  ]
}

### battle_royale.initProgression

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.registerSystemMessagesTypes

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

- battle_royale — IMPORTS → battle_royale.abilities (Runtime module namespace reference)
- battle_royale — IMPORTS → battle_royale.cgf_components (Runtime module namespace reference)
- battle_royale — IMPORTS → battle_royale.gui (Runtime module namespace reference)
- battle_royale — IMPORTS → battle_royale.input_profiles (Runtime module namespace reference)
- battle_royale — IMPORTS → battle_royale.mechanics (Runtime module namespace reference)
- battle_royale — IMPORTS → battle_royale.messenger (Runtime module namespace reference)
- battle_royale — IMPORTS → battle_royale.notification (Runtime module namespace reference)
- battle_royale — IMPORTS → battle_royale.skeletons (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:49Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 8 relationships.
