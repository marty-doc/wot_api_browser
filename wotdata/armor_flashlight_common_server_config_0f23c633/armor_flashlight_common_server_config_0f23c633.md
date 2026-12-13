# armor_flashlight_common.server_config runtime API

- Module: armor_flashlight_common.server_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:31Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### armor_flashlight_common.server_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "attribute_count": 14, 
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
  "owner_class": "armor_flashlight_common.server_config.GameParamsSchema"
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
  "attribute_count": 6, 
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
  "owner_class": "armor_flashlight_common.server_config.ServerConfigModel"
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

- 2026-12-12T22:37:31Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 7 relationships.
