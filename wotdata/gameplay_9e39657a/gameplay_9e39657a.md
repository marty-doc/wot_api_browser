# gameplay runtime API

- Module: gameplay
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:23Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### gameplay

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "absolute_import", 
    "blockers", 
    "delegator", 
    "getGameplayConfig", 
    "listeners", 
    "machine", 
    "observers", 
    "states"
  ]
}

### gameplay.getGameplayConfig

- Kind: function
- Signature: (manager)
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

- gameplay — IMPORTS → gameplay.blockers (Runtime module namespace reference)
- gameplay — IMPORTS → gameplay.delegator (Runtime module namespace reference)
- gameplay — IMPORTS → gameplay.listeners (Runtime module namespace reference)
- gameplay — IMPORTS → gameplay.machine (Runtime module namespace reference)
- gameplay — IMPORTS → gameplay.observers (Runtime module namespace reference)
- gameplay — IMPORTS → gameplay.states (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:48Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 6 relationships.
