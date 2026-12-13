# grinch_progression_common runtime API

- Module: grinch_progression_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:58Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### grinch_progression_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "absolute_import", 
    "getAvailableForClaimingSteps", 
    "grinch_progression_account_commands", 
    "grinch_progression_constants", 
    "isProgressionCompleted", 
    "typing"
  ]
}

### grinch_progression_common.getAvailableForClaimingSteps

- Kind: function
- Signature: (activeChaptersConfig, progression, tokensCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch_progression_common.isProgressionCompleted

- Kind: function
- Signature: (activeChaptersConf, progression)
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

- grinch_progression_common — IMPORTS → grinch_progression_common.grinch_progression_account_commands (Runtime module namespace reference)
- grinch_progression_common — IMPORTS → grinch_progression_common.grinch_progression_constants (Runtime module namespace reference)
- grinch_progression_common — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:28Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 3 relationships.
