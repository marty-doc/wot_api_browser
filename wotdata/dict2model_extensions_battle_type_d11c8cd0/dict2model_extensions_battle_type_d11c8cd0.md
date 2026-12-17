# dict2model.extensions.battle_type runtime API

- Module: dict2model.extensions.battle_type
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:04Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### dict2model.extensions.battle_type

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_NAMES", 
    "ARENA_GAMEPLAY_NAMES", 
    "BattleTypeModel", 
    "BattleTypesModel", 
    "BattleTypesModelType", 
    "BattleTypesSchema", 
    "Schema", 
    "String", 
    "UniCapList", 
    "_battleTypeSchema", 
    "absolute_import", 
    "models", 
    "typing", 
    "validate"
  ]
}

### dict2model.extensions.battle_type.BattleTypeModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_reprArgs", 
    "arenaBonusType", 
    "gameplayNames"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### dict2model.extensions.battle_type.BattleTypeModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.extensions.battle_type.BattleTypeModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/extensions/battle_type.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.extensions.battle_type.BattleTypesModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_gameplayByBattleType", 
    "_reprArgs", 
    "battleTypes", 
    "isSuitableForBattleType"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### dict2model.extensions.battle_type.BattleTypesModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.extensions.battle_type.BattleTypesModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/extensions/battle_type.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.extensions.battle_type.BattleTypesModel.isSuitableForBattleType

- Kind: method
- Signature: (self, arenaBonusType, gameplayName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.extensions.battle_type.BattleTypesModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaBonusType", 
      "gameplayName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/extensions/battle_type.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.extensions.battle_type.BattleTypesSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### dict2model.extensions.battle_type.Schema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### dict2model.extensions.battle_type.Schema._deserialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.extensions.battle_type.Schema", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "incoming", 
      "filter_", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/common/dict2model/schemas.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.extensions.battle_type.Schema._serialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.extensions.battle_type.Schema", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "incoming", 
      "filter_", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/common/dict2model/schemas.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.extensions.battle_type.Schema.deserialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.extensions.battle_type.Schema", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "incoming", 
      "filter_", 
      "silent", 
      "logError", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "", 
      "False", 
      "True", 
      "False"
    ], 
    "filename": "scripts/common/dict2model/schemas.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.extensions.battle_type.Schema.serialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.extensions.battle_type.Schema", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "incoming", 
      "filter_", 
      "silent", 
      "logError", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "", 
      "False", 
      "True", 
      "False"
    ], 
    "filename": "scripts/common/dict2model/schemas.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.extensions.battle_type.String

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_convert", 
    "_deserialize", 
    "_serialize"
  ], 
  "bases": [
    "dict2model.fields.Field"
  ]
}

### dict2model.extensions.battle_type.String._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.extensions.battle_type.String", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "incoming", 
      "skipValidation"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.extensions.battle_type.String._deserialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.extensions.battle_type.String", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "incoming", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.extensions.battle_type.String._serialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.extensions.battle_type.String", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "incoming", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.extensions.battle_type.UniCapList

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "dict2model.fields.List"
  ]
}

### dict2model.extensions.battle_type.UniCapList._convert

- Kind: method
- Signature: (self, incoming, skipValidation, converter, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.extensions.battle_type.UniCapList", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "incoming", 
      "skipValidation", 
      "converter"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- dict2model.extensions.battle_type.BattleTypeModel — DECLARES_METHOD → dict2model.extensions.battle_type.BattleTypeModel._reprArgs (Runtime class dictionary)
- dict2model.extensions.battle_type.BattleTypeModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- dict2model.extensions.battle_type.BattleTypesModel — DECLARES_METHOD → dict2model.extensions.battle_type.BattleTypesModel._reprArgs (Runtime class dictionary)
- dict2model.extensions.battle_type.BattleTypesModel — DECLARES_METHOD → dict2model.extensions.battle_type.BattleTypesModel.isSuitableForBattleType (Runtime class dictionary)
- dict2model.extensions.battle_type.BattleTypesModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- dict2model.extensions.battle_type.BattleTypesSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- dict2model.extensions.battle_type.Schema — DECLARES_METHOD → dict2model.extensions.battle_type.Schema._deserialize (Runtime class dictionary)
- dict2model.extensions.battle_type.Schema — DECLARES_METHOD → dict2model.extensions.battle_type.Schema._serialize (Runtime class dictionary)
- dict2model.extensions.battle_type.Schema — DECLARES_METHOD → dict2model.extensions.battle_type.Schema.deserialize (Runtime class dictionary)
- dict2model.extensions.battle_type.Schema — DECLARES_METHOD → dict2model.extensions.battle_type.Schema.serialize (Runtime class dictionary)
- dict2model.extensions.battle_type.Schema — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- dict2model.extensions.battle_type.String — DECLARES_METHOD → dict2model.extensions.battle_type.String._convert (Runtime class dictionary)
- dict2model.extensions.battle_type.String — DECLARES_METHOD → dict2model.extensions.battle_type.String._deserialize (Runtime class dictionary)
- dict2model.extensions.battle_type.String — DECLARES_METHOD → dict2model.extensions.battle_type.String._serialize (Runtime class dictionary)
- dict2model.extensions.battle_type.String — INHERITS → dict2model.fields.Field (Runtime class __bases__)
- dict2model.extensions.battle_type.UniCapList — DECLARES_METHOD → dict2model.extensions.battle_type.UniCapList._convert (Runtime class dictionary)
- dict2model.extensions.battle_type.UniCapList — INHERITS → dict2model.fields.List (Runtime class __bases__)
- dict2model.extensions.battle_type — IMPORTS → dict2model.models (Runtime module namespace reference)
- dict2model.extensions.battle_type — IMPORTS → dict2model.validate (Runtime module namespace reference)
- dict2model.extensions.battle_type — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:04Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 20 relationships.
