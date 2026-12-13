# holiday_ops_common.configs.celebrity_config runtime API

- Module: holiday_ops_common.configs.celebrity_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:29Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### holiday_ops_common.configs.celebrity_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CelebrityConfig", 
    "CelebrityConsts", 
    "Dict", 
    "absolute_import"
  ]
}

### holiday_ops_common.configs.celebrity_config.CelebrityConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_config", 
    "getQuestCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.configs.celebrity_config.CelebrityConfig.getQuestCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.celebrity_config.CelebrityConfig"
}

### holiday_ops_common.configs.celebrity_config.CelebrityConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CONFIG_NAME", 
    "QUEST_COUNT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.configs.celebrity_config.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops_common.configs.celebrity_config.CelebrityConfig — DECLARES_METHOD → holiday_ops_common.configs.celebrity_config.CelebrityConfig.getQuestCount (Runtime class dictionary)
- holiday_ops_common.configs.celebrity_config.CelebrityConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.celebrity_config.CelebrityConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.celebrity_config.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- holiday_ops_common.configs.celebrity_config.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:29Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 5 relationships.
