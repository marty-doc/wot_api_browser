# helpers.prefab_effects runtime API

- Module: helpers.prefab_effects
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:21Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### helpers.prefab_effects

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "INVALID_EFFECT_INDEX", 
    "IS_DEVELOPMENT", 
    "VEHICLE_HIT_EFFECT", 
    "_DEFAULT_ENABLED_FOR_BATTLE", 
    "_cachedPrefabEffectsAvailable", 
    "_checkHitTypeOverride", 
    "_resolveShotEffectItem", 
    "absolute_import", 
    "getDebugForceHitType", 
    "getPrefabEffectsAvailable", 
    "resetCachePrefabEffectsEnabledForBattle", 
    "resolveDamageStickerPrefab", 
    "resolveGunPrefabEffects", 
    "resolvePrefabStickerID", 
    "resolveShotPrefabEffect", 
    "setCachePrefabEffectsEnabledForBattle", 
    "setPrefabEffectsEnabledForBattle", 
    "vehicles"
  ]
}

### helpers.prefab_effects.INVALID_EFFECT_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.prefab_effects.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### helpers.prefab_effects.VEHICLE_HIT_EFFECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ARMOR_NOT_PIERCED", 
    "ARMOR_PIERCED", 
    "ARMOR_PIERCED_DEVICE_DAMAGED", 
    "ARMOR_PIERCED_NO_DAMAGE", 
    "CRITICAL_HIT", 
    "FINAL_RICOCHET", 
    "INTERMEDIATE_RICOCHET", 
    "INVALID", 
    "MAX_CODE", 
    "PIERCED_DAMAGED_HITS", 
    "PIERCED_HITS", 
    "RICOCHETS", 
    "_GROUP_MAPPING", 
    "getEffectGroup"
  ], 
  "bases": []
}

### helpers.prefab_effects.VEHICLE_HIT_EFFECT.getEffectGroup

- Kind: method
- Signature: (cls, hitEffect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.prefab_effects.VEHICLE_HIT_EFFECT"
}

### helpers.prefab_effects._DEFAULT_ENABLED_FOR_BATTLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### helpers.prefab_effects._cachedPrefabEffectsAvailable

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### helpers.prefab_effects._checkHitTypeOverride

- Kind: function
- Signature: (hitType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.prefab_effects._resolveShotEffectItem

- Kind: function
- Signature: (prefabEffIndex, hitType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.prefab_effects.getDebugForceHitType

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getDebugForceHitType() -> Optional[int]


Attributes JSON:
{
  "callable": true
}

### helpers.prefab_effects.getPrefabEffectsAvailable

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getPrefabEffectsAvailable() -> bool


Attributes JSON:
{
  "callable": true
}

### helpers.prefab_effects.resetCachePrefabEffectsEnabledForBattle

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.prefab_effects.resolveDamageStickerPrefab

- Kind: function
- Signature: (prefabEffIndex, hitType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.prefab_effects.resolveGunPrefabEffects

- Kind: function
- Signature: (gunPrefabEffects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.prefab_effects.resolvePrefabStickerID

- Kind: function
- Signature: (prefabEffIndex, hitType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.prefab_effects.resolveShotPrefabEffect

- Kind: function
- Signature: (prefabEffIndex, hitType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.prefab_effects.setCachePrefabEffectsEnabledForBattle

- Kind: function
- Signature: (enabledForBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.prefab_effects.setPrefabEffectsEnabledForBattle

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

- helpers.prefab_effects.VEHICLE_HIT_EFFECT — DECLARES_METHOD → helpers.prefab_effects.VEHICLE_HIT_EFFECT.getEffectGroup (Runtime class dictionary)
- helpers.prefab_effects — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:21Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 2 relationships.
