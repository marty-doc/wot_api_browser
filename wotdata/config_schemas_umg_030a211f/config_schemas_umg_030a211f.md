# config_schemas.umg runtime API

- Module: config_schemas.umg
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:42Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### config_schemas.umg

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "GameParamsSchema", 
    "WeightModel", 
    "WeightsModel", 
    "_weightSchema", 
    "absolute_import", 
    "fields", 
    "models", 
    "schemas", 
    "typing", 
    "umgEventsConfigSchema", 
    "umgMissionsConfigSchema", 
    "validate"
  ]
}

### config_schemas.umg.GameParamsSchema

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

### config_schemas.umg.GameParamsSchema.getModel

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "config_schemas.umg.GameParamsSchema", 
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

### config_schemas.umg.GameParamsSchema.gpKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "config_schemas.umg.GameParamsSchema"
}

### config_schemas.umg.WeightModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_reprArgs", 
    "name", 
    "weight"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### config_schemas.umg.WeightModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "config_schemas.umg.WeightModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/config_schemas/umg.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### config_schemas.umg.WeightsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_reprArgs", 
    "_weightByName", 
    "getWeightByName", 
    "weights"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### config_schemas.umg.WeightsModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "config_schemas.umg.WeightsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/config_schemas/umg.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### config_schemas.umg.WeightsModel.getWeightByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "config_schemas.umg.WeightsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/config_schemas/umg.py", 
    "first_line": 30, 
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

- config_schemas.umg.GameParamsSchema — DECLARES_METHOD → config_schemas.umg.GameParamsSchema.getModel (Runtime class dictionary)
- config_schemas.umg.GameParamsSchema — DECLARES_PROPERTY → config_schemas.umg.GameParamsSchema.gpKey (Runtime property descriptor)
- config_schemas.umg.GameParamsSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- config_schemas.umg.WeightModel — DECLARES_METHOD → config_schemas.umg.WeightModel._reprArgs (Runtime class dictionary)
- config_schemas.umg.WeightModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- config_schemas.umg.WeightsModel — DECLARES_METHOD → config_schemas.umg.WeightsModel._reprArgs (Runtime class dictionary)
- config_schemas.umg.WeightsModel — DECLARES_METHOD → config_schemas.umg.WeightsModel.getWeightByName (Runtime class dictionary)
- config_schemas.umg.WeightsModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- config_schemas.umg — IMPORTS → dict2model.fields (Runtime module namespace reference)
- config_schemas.umg — IMPORTS → dict2model.models (Runtime module namespace reference)
- config_schemas.umg — IMPORTS → dict2model.schemas (Runtime module namespace reference)
- config_schemas.umg — IMPORTS → dict2model.validate (Runtime module namespace reference)
- config_schemas.umg — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:42Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 13 relationships.
