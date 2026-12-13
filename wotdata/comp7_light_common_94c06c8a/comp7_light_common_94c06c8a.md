# comp7_light_common runtime API

- Module: comp7_light_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:53Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### comp7_light_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "absolute_import", 
    "addArenaGuiTypesFromExtension", 
    "addClientUnitCmd", 
    "addInvitationTypes", 
    "addPrebattleTypesFromExtension", 
    "addRosterTypes", 
    "battle_results", 
    "comp7_light_constants", 
    "constants", 
    "injectCommonConstants", 
    "injectConsts", 
    "injectSquadConsts", 
    "items"
  ]
}

### comp7_light_common.addArenaGuiTypesFromExtension

- Kind: function
- Signature: (extArenaGuiType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light_common.addClientUnitCmd

- Kind: function
- Signature: (extClientUnitCmd, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light_common.addInvitationTypes

- Kind: function
- Signature: (extInvitationType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light_common.addPrebattleTypesFromExtension

- Kind: function
- Signature: (extPrebattleType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light_common.addRosterTypes

- Kind: function
- Signature: (extRosterType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light_common.injectCommonConstants

- Kind: function
- Signature: (personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light_common.injectConsts

- Kind: function
- Signature: (personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light_common.injectSquadConsts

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

- comp7_light_common — IMPORTS → comp7_light_common.battle_results (Runtime module namespace reference)
- comp7_light_common — IMPORTS → comp7_light_common.items (Runtime module namespace reference)
- comp7_light_common — IMPORTS → comp7_light_constants (Runtime module namespace reference)
- comp7_light_common — IMPORTS → constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:53Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 4 relationships.
