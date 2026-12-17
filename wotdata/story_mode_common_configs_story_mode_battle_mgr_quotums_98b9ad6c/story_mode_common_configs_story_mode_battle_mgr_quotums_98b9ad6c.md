# story_mode_common.configs.story_mode_battle_mgr_quotums runtime API

- Module: story_mode_common.configs.story_mode_battle_mgr_quotums
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:28Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### story_mode_common.configs.story_mode_battle_mgr_quotums

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "GameParamsSchema", 
    "PRIORITY", 
    "QuotumModel", 
    "QuotumsModel", 
    "absolute_import", 
    "exceptions", 
    "fields", 
    "models", 
    "quotumSchema", 
    "quotumsSchema", 
    "schemas", 
    "typing", 
    "validate", 
    "validatePriorityies"
  ]
}

### story_mode_common.configs.story_mode_battle_mgr_quotums.GameParamsSchema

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

### story_mode_common.configs.story_mode_battle_mgr_quotums.GameParamsSchema.getModel

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.story_mode_battle_mgr_quotums.GameParamsSchema", 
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

### story_mode_common.configs.story_mode_battle_mgr_quotums.GameParamsSchema.gpKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_common.configs.story_mode_battle_mgr_quotums.GameParamsSchema"
}

### story_mode_common.configs.story_mode_battle_mgr_quotums.PRIORITY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### story_mode_common.configs.story_mode_battle_mgr_quotums.QuotumModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "priority", 
    "quotum"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode_common.configs.story_mode_battle_mgr_quotums.QuotumsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "quotums"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode_common.configs.story_mode_battle_mgr_quotums.validatePriorityies

- Kind: function
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_battle_mgr_quotums.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- story_mode_common.configs.story_mode_battle_mgr_quotums.GameParamsSchema — DECLARES_METHOD → story_mode_common.configs.story_mode_battle_mgr_quotums.GameParamsSchema.getModel (Runtime class dictionary)
- story_mode_common.configs.story_mode_battle_mgr_quotums.GameParamsSchema — DECLARES_PROPERTY → story_mode_common.configs.story_mode_battle_mgr_quotums.GameParamsSchema.gpKey (Runtime property descriptor)
- story_mode_common.configs.story_mode_battle_mgr_quotums.GameParamsSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- story_mode_common.configs.story_mode_battle_mgr_quotums.PRIORITY — INHERITS → enum.IntEnum (Runtime class __bases__)
- story_mode_common.configs.story_mode_battle_mgr_quotums.QuotumModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_battle_mgr_quotums.QuotumsModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_battle_mgr_quotums — IMPORTS → dict2model.exceptions (Runtime module namespace reference)
- story_mode_common.configs.story_mode_battle_mgr_quotums — IMPORTS → dict2model.fields (Runtime module namespace reference)
- story_mode_common.configs.story_mode_battle_mgr_quotums — IMPORTS → dict2model.models (Runtime module namespace reference)
- story_mode_common.configs.story_mode_battle_mgr_quotums — IMPORTS → dict2model.schemas (Runtime module namespace reference)
- story_mode_common.configs.story_mode_battle_mgr_quotums — IMPORTS → dict2model.validate (Runtime module namespace reference)
- story_mode_common.configs.story_mode_battle_mgr_quotums — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:28Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 12 relationships.
