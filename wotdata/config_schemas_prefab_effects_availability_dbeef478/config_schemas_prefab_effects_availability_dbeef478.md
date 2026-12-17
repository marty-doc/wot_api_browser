# config_schemas.prefab_effects_availability runtime API

- Module: config_schemas.prefab_effects_availability
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:41Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### config_schemas.prefab_effects_availability

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "GameParamsSchema", 
    "PrefabEffectsAvailabilityModel", 
    "absolute_import", 
    "fields", 
    "models", 
    "prefabEffectsAvailabilitySchema"
  ]
}

### config_schemas.prefab_effects_availability.GameParamsSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_gameParamsKey", 
    "getModel", 
    "gpKey", 
    "readers", 
    "usedInReplay"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### config_schemas.prefab_effects_availability.GameParamsSchema.getModel

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "config_schemas.prefab_effects_availability.GameParamsSchema", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/game_params_common/schema.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### config_schemas.prefab_effects_availability.GameParamsSchema.gpKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "config_schemas.prefab_effects_availability.GameParamsSchema"
}

### config_schemas.prefab_effects_availability.PrefabEffectsAvailabilityModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "enabled", 
    "switchEnabled"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- config_schemas.prefab_effects_availability.GameParamsSchema — DECLARES_METHOD → config_schemas.prefab_effects_availability.GameParamsSchema.getModel (Runtime class dictionary)
- config_schemas.prefab_effects_availability.GameParamsSchema — DECLARES_PROPERTY → config_schemas.prefab_effects_availability.GameParamsSchema.gpKey (Runtime property descriptor)
- config_schemas.prefab_effects_availability.GameParamsSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- config_schemas.prefab_effects_availability.PrefabEffectsAvailabilityModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- config_schemas.prefab_effects_availability — IMPORTS → dict2model.fields (Runtime module namespace reference)
- config_schemas.prefab_effects_availability — IMPORTS → dict2model.models (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:41Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 6 relationships.
