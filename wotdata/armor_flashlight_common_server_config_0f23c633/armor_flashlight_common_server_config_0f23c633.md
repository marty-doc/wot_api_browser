# armor_flashlight_common.server_config runtime API

- Module: armor_flashlight_common.server_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:34Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### armor_flashlight_common.server_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "GameParamsSchema", 
    "ServerConfigModel", 
    "absolute_import", 
    "fields", 
    "models", 
    "serverConfigSchema"
  ]
}

### armor_flashlight_common.server_config.GameParamsSchema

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

### armor_flashlight_common.server_config.GameParamsSchema.getModel

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "armor_flashlight_common.server_config.GameParamsSchema", 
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

### armor_flashlight_common.server_config.GameParamsSchema.gpKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "armor_flashlight_common.server_config.GameParamsSchema"
}

### armor_flashlight_common.server_config.ServerConfigModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_reprArgs", 
    "enabled"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### armor_flashlight_common.server_config.ServerConfigModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "armor_flashlight_common.server_config.ServerConfigModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/armor_flashlight_common/server_config.py", 
    "first_line": 15, 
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

- armor_flashlight_common.server_config.GameParamsSchema — DECLARES_METHOD → armor_flashlight_common.server_config.GameParamsSchema.getModel (Runtime class dictionary)
- armor_flashlight_common.server_config.GameParamsSchema — DECLARES_PROPERTY → armor_flashlight_common.server_config.GameParamsSchema.gpKey (Runtime property descriptor)
- armor_flashlight_common.server_config.GameParamsSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- armor_flashlight_common.server_config.ServerConfigModel — DECLARES_METHOD → armor_flashlight_common.server_config.ServerConfigModel._reprArgs (Runtime class dictionary)
- armor_flashlight_common.server_config.ServerConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- armor_flashlight_common.server_config — IMPORTS → dict2model.fields (Runtime module namespace reference)
- armor_flashlight_common.server_config — IMPORTS → dict2model.models (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:34Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 7 relationships.
