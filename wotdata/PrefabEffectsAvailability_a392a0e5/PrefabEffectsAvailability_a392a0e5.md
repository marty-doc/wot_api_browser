# PrefabEffectsAvailability runtime API

- Module: PrefabEffectsAvailability
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:28Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### PrefabEffectsAvailability

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getDebugForceHitType() -> Optional[int]\n", 
    "kind": "native_callable"
  }
}

### PrefabEffectsAvailability.getPrefabEffectsAvailable

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getPrefabEffectsAvailable() -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getPrefabEffectsAvailable() -> bool\n", 
    "kind": "native_callable"
  }
}

### PrefabEffectsAvailability.setPrefabEffectsEnabledForBattle

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setPrefabEffectsEnabledForBattle(enabledForBattle: bool) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setPrefabEffectsEnabledForBattle(enabledForBattle: bool) -> None\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:28Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 0 relationships.
