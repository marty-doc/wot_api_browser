# config_schemas.umg_config runtime API

- Module: config_schemas.umg_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:42Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### config_schemas.umg_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ConfigModel", 
    "GameParamsSchema", 
    "SlideModel", 
    "absolute_import", 
    "fields", 
    "models", 
    "schemas", 
    "slideSchema", 
    "typing", 
    "umgConfigSchema"
  ]
}

### config_schemas.umg_config.ConfigModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_reprArgs", 
    "enableAllDaily", 
    "enableAllWeekly", 
    "enableDailyWeeklyUI", 
    "enablePM3Banner", 
    "slides"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### config_schemas.umg_config.ConfigModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "config_schemas.umg_config.ConfigModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/config_schemas/umg_config.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### config_schemas.umg_config.GameParamsSchema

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

### config_schemas.umg_config.GameParamsSchema.getModel

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "config_schemas.umg_config.GameParamsSchema", 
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

### config_schemas.umg_config.GameParamsSchema.gpKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "config_schemas.umg_config.GameParamsSchema"
}

### config_schemas.umg_config.SlideModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_reprArgs", 
    "enabled", 
    "name", 
    "priority"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### config_schemas.umg_config.SlideModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "config_schemas.umg_config.SlideModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/config_schemas/umg_config.py", 
    "first_line": 35, 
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

- config_schemas.umg_config.ConfigModel — DECLARES_METHOD → config_schemas.umg_config.ConfigModel._reprArgs (Runtime class dictionary)
- config_schemas.umg_config.ConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- config_schemas.umg_config.GameParamsSchema — DECLARES_METHOD → config_schemas.umg_config.GameParamsSchema.getModel (Runtime class dictionary)
- config_schemas.umg_config.GameParamsSchema — DECLARES_PROPERTY → config_schemas.umg_config.GameParamsSchema.gpKey (Runtime property descriptor)
- config_schemas.umg_config.GameParamsSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- config_schemas.umg_config.SlideModel — DECLARES_METHOD → config_schemas.umg_config.SlideModel._reprArgs (Runtime class dictionary)
- config_schemas.umg_config.SlideModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- config_schemas.umg_config — IMPORTS → dict2model.fields (Runtime module namespace reference)
- config_schemas.umg_config — IMPORTS → dict2model.models (Runtime module namespace reference)
- config_schemas.umg_config — IMPORTS → dict2model.schemas (Runtime module namespace reference)
- config_schemas.umg_config — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:42Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 11 relationships.
