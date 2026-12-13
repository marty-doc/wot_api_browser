# fun_random_common runtime API

- Module: fun_random_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:17Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### fun_random_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "absolute_import", 
    "addArenaBonusTypesFromExtension", 
    "addArenaGuiTypesFromExtension", 
    "battle_results", 
    "constants", 
    "fun_battle_mode", 
    "fun_constants", 
    "fun_roster_config", 
    "initSquadCommonTypes", 
    "injectConsts", 
    "injectSquadConsts"
  ]
}

### fun_random_common.addArenaBonusTypesFromExtension

- Kind: function
- Signature: (extArenaBonusType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random_common.addArenaGuiTypesFromExtension

- Kind: function
- Signature: (extArenaGuiType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random_common.initSquadCommonTypes

- Kind: function
- Signature: (extConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random_common.injectConsts

- Kind: function
- Signature: (personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random_common.injectSquadConsts

- Kind: function
- Signature: (personality)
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

- fun_random_common — IMPORTS → constants (Runtime module namespace reference)
- fun_random_common — IMPORTS → fun_random_common.battle_results (Runtime module namespace reference)
- fun_random_common — IMPORTS → fun_random_common.fun_battle_mode (Runtime module namespace reference)
- fun_random_common — IMPORTS → fun_random_common.fun_constants (Runtime module namespace reference)
- fun_random_common — IMPORTS → fun_random_common.fun_roster_config (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:34Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
