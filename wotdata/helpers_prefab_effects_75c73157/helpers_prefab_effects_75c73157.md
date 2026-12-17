# helpers.prefab_effects runtime API

- Module: helpers.prefab_effects
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:48Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### helpers.prefab_effects

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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
  "attribute_count": 14, 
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
  "owner_class": "helpers.prefab_effects.VEHICLE_HIT_EFFECT", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "hitEffect"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "hitType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/prefab_effects.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.prefab_effects._resolveShotEffectItem

- Kind: function
- Signature: (prefabEffIndex, hitType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "prefabEffIndex", 
      "hitType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/prefab_effects.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.prefab_effects.getDebugForceHitType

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

### helpers.prefab_effects.getPrefabEffectsAvailable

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

### helpers.prefab_effects.resetCachePrefabEffectsEnabledForBattle

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/prefab_effects.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.prefab_effects.resolveDamageStickerPrefab

- Kind: function
- Signature: (prefabEffIndex, hitType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "prefabEffIndex", 
      "hitType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/prefab_effects.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.prefab_effects.resolveGunPrefabEffects

- Kind: function
- Signature: (gunPrefabEffects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gunPrefabEffects"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/prefab_effects.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.prefab_effects.resolvePrefabStickerID

- Kind: function
- Signature: (prefabEffIndex, hitType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "prefabEffIndex", 
      "hitType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/prefab_effects.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.prefab_effects.resolveShotPrefabEffect

- Kind: function
- Signature: (prefabEffIndex, hitType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "prefabEffIndex", 
      "hitType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/prefab_effects.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.prefab_effects.setCachePrefabEffectsEnabledForBattle

- Kind: function
- Signature: (enabledForBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "enabledForBattle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/prefab_effects.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.prefab_effects.setPrefabEffectsEnabledForBattle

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

- helpers.prefab_effects.VEHICLE_HIT_EFFECT — DECLARES_METHOD → helpers.prefab_effects.VEHICLE_HIT_EFFECT.getEffectGroup (Runtime class dictionary)
- helpers.prefab_effects — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:48Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 2 relationships.
