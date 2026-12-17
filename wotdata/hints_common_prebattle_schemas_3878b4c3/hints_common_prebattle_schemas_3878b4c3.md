# hints_common.prebattle.schemas runtime API

- Module: hints_common.prebattle.schemas
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:51:29Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### hints_common.prebattle.schemas

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_IDS", 
    "BaseHintModel", 
    "BaseHintSchema", 
    "Boolean", 
    "GameParamsSchema", 
    "HintModel", 
    "HintSchema", 
    "Integer", 
    "List", 
    "PrebattleHintsConfigModel", 
    "Schema", 
    "SoftException", 
    "String", 
    "_BHMType", 
    "absolute_import", 
    "configSchema", 
    "hintSchema", 
    "models", 
    "typing", 
    "validate"
  ]
}

### hints_common.prebattle.schemas.BaseHintModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_VIEW_CLASS_DELIMITER", 
    "_reprArgs", 
    "hintType", 
    "isEnabledFor", 
    "splitViewClass", 
    "viewClass"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### hints_common.prebattle.schemas.BaseHintModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.schemas.BaseHintModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/prebattle/schemas.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.prebattle.schemas.BaseHintModel.isEnabledFor

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.schemas.BaseHintModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/prebattle/schemas.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.prebattle.schemas.BaseHintModel.splitViewClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.schemas.BaseHintModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/prebattle/schemas.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.prebattle.schemas.BaseHintSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "validateRegistered"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### hints_common.prebattle.schemas.BaseHintSchema.validateRegistered

- Kind: method
- Signature: (self, hints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.schemas.BaseHintSchema", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/prebattle/schemas.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.prebattle.schemas.Boolean

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_convert", 
    "_deserialize", 
    "_falseValues", 
    "_serialize", 
    "_trueValues"
  ], 
  "bases": [
    "dict2model.fields.Field"
  ]
}

### hints_common.prebattle.schemas.Boolean._convert

- Kind: method
- Signature: (self, incoming)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.schemas.Boolean", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incoming"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.prebattle.schemas.Boolean._deserialize

- Kind: method
- Signature: (self, incoming, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.schemas.Boolean", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incoming"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### hints_common.prebattle.schemas.Boolean._serialize

- Kind: method
- Signature: (self, incoming, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.schemas.Boolean", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incoming"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/fields.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### hints_common.prebattle.schemas.GameParamsSchema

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

### hints_common.prebattle.schemas.GameParamsSchema.getModel

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.schemas.GameParamsSchema", 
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

### hints_common.prebattle.schemas.GameParamsSchema.gpKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints_common.prebattle.schemas.GameParamsSchema"
}

### hints_common.prebattle.schemas.HintModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "arenaBonusTypes", 
    "isEnabledFor"
  ], 
  "bases": [
    "hints_common.prebattle.schemas.BaseHintModel"
  ]
}

### hints_common.prebattle.schemas.HintModel.isEnabledFor

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.schemas.HintModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/prebattle/schemas.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.prebattle.schemas.HintSchema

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
    "hints_common.prebattle.schemas.BaseHintSchema"
  ]
}

### hints_common.prebattle.schemas.Integer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "numberType"
  ], 
  "bases": [
    "dict2model.fields.Number"
  ]
}

### hints_common.prebattle.schemas.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_convert", 
    "_deserialize", 
    "_fieldOrSchema", 
    "_serialize"
  ], 
  "bases": [
    "dict2model.fields.Field"
  ]
}

### hints_common.prebattle.schemas.List._convert

- Kind: method
- Signature: (self, incoming, skipValidation, converter, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.schemas.List", 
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
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### hints_common.prebattle.schemas.List._deserialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.schemas.List", 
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
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### hints_common.prebattle.schemas.List._serialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.schemas.List", 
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
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### hints_common.prebattle.schemas.PrebattleHintsConfigModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_reprArgs", 
    "battleTimerThreshold", 
    "enabled"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### hints_common.prebattle.schemas.PrebattleHintsConfigModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.schemas.PrebattleHintsConfigModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/prebattle/schemas.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.prebattle.schemas.Schema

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

### hints_common.prebattle.schemas.Schema._deserialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.schemas.Schema", 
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

### hints_common.prebattle.schemas.Schema._serialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.schemas.Schema", 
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

### hints_common.prebattle.schemas.Schema.deserialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.schemas.Schema", 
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

### hints_common.prebattle.schemas.Schema.serialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.schemas.Schema", 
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

### hints_common.prebattle.schemas.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### hints_common.prebattle.schemas.String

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

### hints_common.prebattle.schemas.String._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.schemas.String", 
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

### hints_common.prebattle.schemas.String._deserialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.schemas.String", 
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

### hints_common.prebattle.schemas.String._serialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.schemas.String", 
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

### hints_common.prebattle.schemas.hintSchema

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "hints_common.prebattle.schemas.HintSchema"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- hints_common.prebattle.schemas.BaseHintModel — DECLARES_METHOD → hints_common.prebattle.schemas.BaseHintModel._reprArgs (Runtime class dictionary)
- hints_common.prebattle.schemas.BaseHintModel — DECLARES_METHOD → hints_common.prebattle.schemas.BaseHintModel.isEnabledFor (Runtime class dictionary)
- hints_common.prebattle.schemas.BaseHintModel — DECLARES_METHOD → hints_common.prebattle.schemas.BaseHintModel.splitViewClass (Runtime class dictionary)
- hints_common.prebattle.schemas.BaseHintModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- hints_common.prebattle.schemas.BaseHintSchema — DECLARES_METHOD → hints_common.prebattle.schemas.BaseHintSchema.validateRegistered (Runtime class dictionary)
- hints_common.prebattle.schemas.BaseHintSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- hints_common.prebattle.schemas.Boolean — DECLARES_METHOD → hints_common.prebattle.schemas.Boolean._convert (Runtime class dictionary)
- hints_common.prebattle.schemas.Boolean — DECLARES_METHOD → hints_common.prebattle.schemas.Boolean._deserialize (Runtime class dictionary)
- hints_common.prebattle.schemas.Boolean — DECLARES_METHOD → hints_common.prebattle.schemas.Boolean._serialize (Runtime class dictionary)
- hints_common.prebattle.schemas.Boolean — INHERITS → dict2model.fields.Field (Runtime class __bases__)
- hints_common.prebattle.schemas.GameParamsSchema — DECLARES_METHOD → hints_common.prebattle.schemas.GameParamsSchema.getModel (Runtime class dictionary)
- hints_common.prebattle.schemas.GameParamsSchema — DECLARES_PROPERTY → hints_common.prebattle.schemas.GameParamsSchema.gpKey (Runtime property descriptor)
- hints_common.prebattle.schemas.GameParamsSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- hints_common.prebattle.schemas.HintModel — DECLARES_METHOD → hints_common.prebattle.schemas.HintModel.isEnabledFor (Runtime class dictionary)
- hints_common.prebattle.schemas.HintModel — INHERITS → hints_common.prebattle.schemas.BaseHintModel (Runtime class __bases__)
- hints_common.prebattle.schemas.HintSchema — INHERITS → hints_common.prebattle.schemas.BaseHintSchema (Runtime class __bases__)
- hints_common.prebattle.schemas.Integer — INHERITS → dict2model.fields.Number (Runtime class __bases__)
- hints_common.prebattle.schemas.List — DECLARES_METHOD → hints_common.prebattle.schemas.List._convert (Runtime class dictionary)
- hints_common.prebattle.schemas.List — DECLARES_METHOD → hints_common.prebattle.schemas.List._deserialize (Runtime class dictionary)
- hints_common.prebattle.schemas.List — DECLARES_METHOD → hints_common.prebattle.schemas.List._serialize (Runtime class dictionary)
- hints_common.prebattle.schemas.List — INHERITS → dict2model.fields.Field (Runtime class __bases__)
- hints_common.prebattle.schemas.PrebattleHintsConfigModel — DECLARES_METHOD → hints_common.prebattle.schemas.PrebattleHintsConfigModel._reprArgs (Runtime class dictionary)
- hints_common.prebattle.schemas.PrebattleHintsConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- hints_common.prebattle.schemas.Schema — DECLARES_METHOD → hints_common.prebattle.schemas.Schema._deserialize (Runtime class dictionary)
- hints_common.prebattle.schemas.Schema — DECLARES_METHOD → hints_common.prebattle.schemas.Schema._serialize (Runtime class dictionary)
- hints_common.prebattle.schemas.Schema — DECLARES_METHOD → hints_common.prebattle.schemas.Schema.deserialize (Runtime class dictionary)
- hints_common.prebattle.schemas.Schema — DECLARES_METHOD → hints_common.prebattle.schemas.Schema.serialize (Runtime class dictionary)
- hints_common.prebattle.schemas.Schema — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- hints_common.prebattle.schemas.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- hints_common.prebattle.schemas.String — DECLARES_METHOD → hints_common.prebattle.schemas.String._convert (Runtime class dictionary)
- hints_common.prebattle.schemas.String — DECLARES_METHOD → hints_common.prebattle.schemas.String._deserialize (Runtime class dictionary)
- hints_common.prebattle.schemas.String — DECLARES_METHOD → hints_common.prebattle.schemas.String._serialize (Runtime class dictionary)
- hints_common.prebattle.schemas.String — INHERITS → dict2model.fields.Field (Runtime class __bases__)
- hints_common.prebattle.schemas — EXPOSES_RUNTIME_INSTANCE → hints_common.prebattle.schemas.HintSchema (Instance found in module global namespace)
- hints_common.prebattle.schemas — IMPORTS → dict2model.models (Runtime module namespace reference)
- hints_common.prebattle.schemas — IMPORTS → dict2model.validate (Runtime module namespace reference)
- hints_common.prebattle.schemas — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:51:29Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 37 relationships.
