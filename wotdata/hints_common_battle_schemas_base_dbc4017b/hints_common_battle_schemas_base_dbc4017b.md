# hints_common.battle.schemas.base runtime API

- Module: hints_common.battle.schemas.base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:51:20Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### hints_common.battle.schemas.base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "BattleTypesModel", 
    "BattleTypesSchema", 
    "CommonHintContextModel", 
    "CommonHintModel", 
    "CommonHintPropsModel", 
    "CommonHintPropsSchema", 
    "CommonHintSchema", 
    "DEFAULT_COMPONENT", 
    "DEFAULT_PRIORITY", 
    "DEFAULT_SCOPE", 
    "HMCContextType", 
    "HMCPropsType", 
    "HMCType", 
    "MAX_PRIORITY", 
    "RESERVED_SCOPES", 
    "SchemaDependentModel", 
    "_logger", 
    "absolute_import", 
    "commonHintContextSchema", 
    "commonHintPropsSchema", 
    "exceptions", 
    "fields", 
    "logging", 
    "models", 
    "patched_typing", 
    "schemas", 
    "typing", 
    "validate", 
    "validateCommonHintPropsModel"
  ]
}

### hints_common.battle.schemas.base.BattleTypesModel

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

### hints_common.battle.schemas.base.BattleTypesModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.battle.schemas.base.BattleTypesModel", 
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

### hints_common.battle.schemas.base.BattleTypesModel.isSuitableForBattleType

- Kind: method
- Signature: (self, arenaBonusType, gameplayName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.battle.schemas.base.BattleTypesModel", 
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

### hints_common.battle.schemas.base.BattleTypesSchema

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

### hints_common.battle.schemas.base.CommonHintContextModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ctx", 
    "_prepare", 
    "_reprArgs", 
    "create"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.SchemaDependentModel"
  ]
}

### hints_common.battle.schemas.base.CommonHintContextModel._prepare

- Kind: method
- Signature: (self, schema, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.battle.schemas.base.CommonHintContextModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "schema"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/battle/schemas/base.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### hints_common.battle.schemas.base.CommonHintContextModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.battle.schemas.base.CommonHintContextModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/battle/schemas/base.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.battle.schemas.base.CommonHintContextModel.create

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.battle.schemas.base.CommonHintContextModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/battle/schemas/base.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.battle.schemas.base.CommonHintModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_prepare", 
    "_reprArgs", 
    "context", 
    "props", 
    "uniqueName", 
    "validate"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.SchemaDependentModel", 
    "py2to3.patched_typing.Generic"
  ]
}

### hints_common.battle.schemas.base.CommonHintModel._prepare

- Kind: method
- Signature: (self, schema, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.battle.schemas.base.CommonHintModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "schema"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/battle/schemas/base.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### hints_common.battle.schemas.base.CommonHintModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.battle.schemas.base.CommonHintModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/battle/schemas/base.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.battle.schemas.base.CommonHintModel.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints_common.battle.schemas.base.CommonHintModel"
}

### hints_common.battle.schemas.base.CommonHintModel.validate

- Kind: method
- Signature: (self, arenaBonusType, gameplayName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.battle.schemas.base.CommonHintModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaBonusType", 
      "gameplayName"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/battle/schemas/base.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### hints_common.battle.schemas.base.CommonHintPropsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_reprArgs", 
    "_uniqueName", 
    "component", 
    "name", 
    "priority", 
    "scope", 
    "skipOverlay", 
    "unique", 
    "uniqueName"
  ], 
  "bases": [
    "dict2model.extensions.battle_type.BattleTypesModel"
  ]
}

### hints_common.battle.schemas.base.CommonHintPropsModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.battle.schemas.base.CommonHintPropsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/battle/schemas/base.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.battle.schemas.base.CommonHintPropsModel.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints_common.battle.schemas.base.CommonHintPropsModel"
}

### hints_common.battle.schemas.base.CommonHintPropsSchema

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
    "dict2model.extensions.battle_type.BattleTypesSchema"
  ]
}

### hints_common.battle.schemas.base.CommonHintSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "contextSchema", 
    "propsSchema"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### hints_common.battle.schemas.base.DEFAULT_COMPONENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### hints_common.battle.schemas.base.DEFAULT_PRIORITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### hints_common.battle.schemas.base.DEFAULT_SCOPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### hints_common.battle.schemas.base.SchemaDependentModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_prepare", 
    "prepare"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### hints_common.battle.schemas.base.SchemaDependentModel._prepare

- Kind: method
- Signature: (self, schema, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.battle.schemas.base.SchemaDependentModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "schema"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/battle/schemas/base.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### hints_common.battle.schemas.base.SchemaDependentModel.prepare

- Kind: method
- Signature: (self, schema, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.battle.schemas.base.SchemaDependentModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "schema"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/battle/schemas/base.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### hints_common.battle.schemas.base._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### hints_common.battle.schemas.base.commonHintPropsSchema

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "hints_common.battle.schemas.base.CommonHintPropsSchema"
}

### hints_common.battle.schemas.base.validateCommonHintPropsModel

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
    "filename": "scripts/common/hints_common/battle/schemas/base.py", 
    "first_line": 133, 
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

- hints_common.battle.schemas.base.BattleTypesModel — DECLARES_METHOD → hints_common.battle.schemas.base.BattleTypesModel._reprArgs (Runtime class dictionary)
- hints_common.battle.schemas.base.BattleTypesModel — DECLARES_METHOD → hints_common.battle.schemas.base.BattleTypesModel.isSuitableForBattleType (Runtime class dictionary)
- hints_common.battle.schemas.base.BattleTypesModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- hints_common.battle.schemas.base.BattleTypesSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- hints_common.battle.schemas.base.CommonHintContextModel — DECLARES_METHOD → hints_common.battle.schemas.base.CommonHintContextModel._prepare (Runtime class dictionary)
- hints_common.battle.schemas.base.CommonHintContextModel — DECLARES_METHOD → hints_common.battle.schemas.base.CommonHintContextModel._reprArgs (Runtime class dictionary)
- hints_common.battle.schemas.base.CommonHintContextModel — DECLARES_METHOD → hints_common.battle.schemas.base.CommonHintContextModel.create (Runtime class dictionary)
- hints_common.battle.schemas.base.CommonHintContextModel — INHERITS → hints_common.battle.schemas.base.SchemaDependentModel (Runtime class __bases__)
- hints_common.battle.schemas.base.CommonHintModel — DECLARES_METHOD → hints_common.battle.schemas.base.CommonHintModel._prepare (Runtime class dictionary)
- hints_common.battle.schemas.base.CommonHintModel — DECLARES_METHOD → hints_common.battle.schemas.base.CommonHintModel._reprArgs (Runtime class dictionary)
- hints_common.battle.schemas.base.CommonHintModel — DECLARES_METHOD → hints_common.battle.schemas.base.CommonHintModel.validate (Runtime class dictionary)
- hints_common.battle.schemas.base.CommonHintModel — DECLARES_PROPERTY → hints_common.battle.schemas.base.CommonHintModel.uniqueName (Runtime property descriptor)
- hints_common.battle.schemas.base.CommonHintModel — INHERITS → hints_common.battle.schemas.base.SchemaDependentModel (Runtime class __bases__)
- hints_common.battle.schemas.base.CommonHintModel — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- hints_common.battle.schemas.base.CommonHintPropsModel — DECLARES_METHOD → hints_common.battle.schemas.base.CommonHintPropsModel._reprArgs (Runtime class dictionary)
- hints_common.battle.schemas.base.CommonHintPropsModel — DECLARES_PROPERTY → hints_common.battle.schemas.base.CommonHintPropsModel.uniqueName (Runtime property descriptor)
- hints_common.battle.schemas.base.CommonHintPropsModel — INHERITS → dict2model.extensions.battle_type.BattleTypesModel (Runtime class __bases__)
- hints_common.battle.schemas.base.CommonHintPropsSchema — INHERITS → dict2model.extensions.battle_type.BattleTypesSchema (Runtime class __bases__)
- hints_common.battle.schemas.base.CommonHintSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- hints_common.battle.schemas.base.SchemaDependentModel — DECLARES_METHOD → hints_common.battle.schemas.base.SchemaDependentModel._prepare (Runtime class dictionary)
- hints_common.battle.schemas.base.SchemaDependentModel — DECLARES_METHOD → hints_common.battle.schemas.base.SchemaDependentModel.prepare (Runtime class dictionary)
- hints_common.battle.schemas.base.SchemaDependentModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- hints_common.battle.schemas.base — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- hints_common.battle.schemas.base — EXPOSES_RUNTIME_INSTANCE → hints_common.battle.schemas.base.CommonHintPropsSchema (Instance found in module global namespace)
- hints_common.battle.schemas.base — IMPORTS → dict2model.exceptions (Runtime module namespace reference)
- hints_common.battle.schemas.base — IMPORTS → dict2model.fields (Runtime module namespace reference)
- hints_common.battle.schemas.base — IMPORTS → dict2model.models (Runtime module namespace reference)
- hints_common.battle.schemas.base — IMPORTS → dict2model.schemas (Runtime module namespace reference)
- hints_common.battle.schemas.base — IMPORTS → dict2model.validate (Runtime module namespace reference)
- hints_common.battle.schemas.base — IMPORTS → logging (Runtime module namespace reference)
- hints_common.battle.schemas.base — IMPORTS → py2to3.patched_typing (Runtime module namespace reference)
- hints_common.battle.schemas.base — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:51:20Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 32 relationships.
