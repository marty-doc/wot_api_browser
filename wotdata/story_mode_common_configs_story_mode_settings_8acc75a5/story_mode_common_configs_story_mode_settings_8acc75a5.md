# story_mode_common.configs.story_mode_settings runtime API

- Module: story_mode_common.configs.story_mode_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:47Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### story_mode_common.configs.story_mode_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "AfkModel", 
    "AfkModesModel", 
    "EntryPointSettingsModel", 
    "GameParamsSchema", 
    "GameParamsScopeFlags", 
    "SettingsModel", 
    "_bannerSettingsSchema", 
    "absolute_import", 
    "afkModesSchema", 
    "afkSchema", 
    "fields", 
    "models", 
    "schemas", 
    "settingsSchema", 
    "typing", 
    "validate"
  ]
}

### story_mode_common.configs.story_mode_settings.AfkModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "arenaWaitPlayerTime", 
    "maxPlayerInactiveTime"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode_common.configs.story_mode_settings.AfkModesModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onboarding", 
    "regular"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode_common.configs.story_mode_settings.EntryPointSettingsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "eventEndAt", 
    "eventStartAt"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode_common.configs.story_mode_settings.GameParamsSchema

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

### story_mode_common.configs.story_mode_settings.GameParamsSchema.getModel

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.story_mode_settings.GameParamsSchema"
}

### story_mode_common.configs.story_mode_settings.GameParamsSchema.gpKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_common.configs.story_mode_settings.GameParamsSchema"
}

### story_mode_common.configs.story_mode_settings.GameParamsScopeFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BASE", 
    "CELL_ARENA", 
    "CLIENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### story_mode_common.configs.story_mode_settings.SettingsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "afk", 
    "enabled", 
    "entryPoint", 
    "eventName", 
    "hideGameLoadingTimeout", 
    "joinToQueueFromLogin", 
    "modeSelectorCardColumn", 
    "modeSelectorCardPriority", 
    "newbieAdvertisingEnabled", 
    "newbieBannerEnabled", 
    "parallaxEnabled", 
    "waitTimeQueue"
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

- story_mode_common.configs.story_mode_settings.AfkModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_settings.AfkModesModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_settings.EntryPointSettingsModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_settings.GameParamsSchema — DECLARES_METHOD → story_mode_common.configs.story_mode_settings.GameParamsSchema.getModel (Runtime class dictionary)
- story_mode_common.configs.story_mode_settings.GameParamsSchema — DECLARES_PROPERTY → story_mode_common.configs.story_mode_settings.GameParamsSchema.gpKey (Runtime property descriptor)
- story_mode_common.configs.story_mode_settings.GameParamsSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- story_mode_common.configs.story_mode_settings.GameParamsScopeFlags — INHERITS → enum.IntEnum (Runtime class __bases__)
- story_mode_common.configs.story_mode_settings.SettingsModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_settings — IMPORTS → dict2model.fields (Runtime module namespace reference)
- story_mode_common.configs.story_mode_settings — IMPORTS → dict2model.models (Runtime module namespace reference)
- story_mode_common.configs.story_mode_settings — IMPORTS → dict2model.schemas (Runtime module namespace reference)
- story_mode_common.configs.story_mode_settings — IMPORTS → dict2model.validate (Runtime module namespace reference)
- story_mode_common.configs.story_mode_settings — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:47Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 13 relationships.
