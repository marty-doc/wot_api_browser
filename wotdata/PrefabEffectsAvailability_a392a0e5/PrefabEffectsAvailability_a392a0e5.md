# PrefabEffectsAvailability runtime API

- Module: PrefabEffectsAvailability
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:25Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### PrefabEffectsAvailability

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getDebugForceHitType", 
    "getPrefabEffectsAvailable", 
    "setPrefabEffectsEnabledForBattle"
  ]
}

### PrefabEffectsAvailability.getDebugForceHitType

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getDebugForceHitType() -> Optional[int]


Attributes JSON:
{
  "callable": true
}

### PrefabEffectsAvailability.getPrefabEffectsAvailable

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getPrefabEffectsAvailable() -> bool


Attributes JSON:
{
  "callable": true
}

### PrefabEffectsAvailability.setPrefabEffectsEnabledForBattle

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setPrefabEffectsEnabledForBattle(enabledForBattle: bool) -> None


Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:25Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 0 relationships.
