# story_mode_common.configs.sounds_schema runtime API

- Module: story_mode_common.configs.sounds_schema
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:46Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### story_mode_common.configs.sounds_schema

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "Schema", 
    "SoftException", 
    "SoundModel", 
    "SoundSchema", 
    "String", 
    "_SoundModelType", 
    "absolute_import", 
    "models", 
    "soundSchema", 
    "typing"
  ]
}

### story_mode_common.configs.sounds_schema.Schema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_checkUnknown", 
    "_deserialize", 
    "_deserializedValidators", 
    "_fields", 
    "_modelClass", 
    "_serialize", 
    "_serializedValidators", 
    "deserialize", 
    "serialize"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### story_mode_common.configs.sounds_schema.Schema._deserialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.sounds_schema.Schema"
}

### story_mode_common.configs.sounds_schema.Schema._serialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.sounds_schema.Schema"
}

### story_mode_common.configs.sounds_schema.Schema.deserialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.sounds_schema.Schema"
}

### story_mode_common.configs.sounds_schema.Schema.serialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.sounds_schema.Schema"
}

### story_mode_common.configs.sounds_schema.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### story_mode_common.configs.sounds_schema.SoundModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "group", 
    "start", 
    "state", 
    "stop"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode_common.configs.sounds_schema.SoundSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### story_mode_common.configs.sounds_schema.String

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_convert", 
    "_deserialize", 
    "_serialize"
  ], 
  "bases": [
    "dict2model.fields.Field"
  ]
}

### story_mode_common.configs.sounds_schema.String._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.sounds_schema.String"
}

### story_mode_common.configs.sounds_schema.String._deserialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.sounds_schema.String"
}

### story_mode_common.configs.sounds_schema.String._serialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.sounds_schema.String"
}

### story_mode_common.configs.sounds_schema.soundSchema

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "story_mode_common.configs.sounds_schema.SoundSchema"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- story_mode_common.configs.sounds_schema.Schema — DECLARES_METHOD → story_mode_common.configs.sounds_schema.Schema._deserialize (Runtime class dictionary)
- story_mode_common.configs.sounds_schema.Schema — DECLARES_METHOD → story_mode_common.configs.sounds_schema.Schema._serialize (Runtime class dictionary)
- story_mode_common.configs.sounds_schema.Schema — DECLARES_METHOD → story_mode_common.configs.sounds_schema.Schema.deserialize (Runtime class dictionary)
- story_mode_common.configs.sounds_schema.Schema — DECLARES_METHOD → story_mode_common.configs.sounds_schema.Schema.serialize (Runtime class dictionary)
- story_mode_common.configs.sounds_schema.Schema — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- story_mode_common.configs.sounds_schema.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- story_mode_common.configs.sounds_schema.SoundModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.sounds_schema.SoundSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- story_mode_common.configs.sounds_schema.String — DECLARES_METHOD → story_mode_common.configs.sounds_schema.String._convert (Runtime class dictionary)
- story_mode_common.configs.sounds_schema.String — DECLARES_METHOD → story_mode_common.configs.sounds_schema.String._deserialize (Runtime class dictionary)
- story_mode_common.configs.sounds_schema.String — DECLARES_METHOD → story_mode_common.configs.sounds_schema.String._serialize (Runtime class dictionary)
- story_mode_common.configs.sounds_schema.String — INHERITS → dict2model.fields.Field (Runtime class __bases__)
- story_mode_common.configs.sounds_schema — EXPOSES_RUNTIME_INSTANCE → story_mode_common.configs.sounds_schema.SoundSchema (Instance found in module global namespace)
- story_mode_common.configs.sounds_schema — IMPORTS → dict2model.models (Runtime module namespace reference)
- story_mode_common.configs.sounds_schema — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:46Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 15 relationships.
