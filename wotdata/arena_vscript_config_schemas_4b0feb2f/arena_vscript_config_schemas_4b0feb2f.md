# arena_vscript_config.schemas runtime API

- Module: arena_vscript_config.schemas
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:30Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### arena_vscript_config.schemas

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ASPECT", 
    "ArenaVScriptsModel", 
    "AspectVScriptsModel", 
    "BattleTypesModel", 
    "BattleTypesSchema", 
    "ConfigModel", 
    "IS_CLIENT", 
    "Schema", 
    "VScriptModel", 
    "VScriptParamModel", 
    "_arenaVScriptSchema", 
    "_aspectVScriptSchema", 
    "_defaultAspectVScriptModel", 
    "_getCurrentAspect", 
    "_validateAnyPlanGiven", 
    "_vscriptParamSchema", 
    "_vscriptSchema", 
    "absolute_import", 
    "configSchema", 
    "fields", 
    "models", 
    "typing", 
    "validate"
  ]
}

### arena_vscript_config.schemas.ASPECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_vscript_config.schemas.ArenaVScriptsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_plans", 
    "_preparePlansForLoader", 
    "_reprArgs", 
    "client", 
    "getPlansForLoader", 
    "server"
  ], 
  "bases": [
    "dict2model.extensions.battle_type.BattleTypesModel"
  ]
}

### arena_vscript_config.schemas.ArenaVScriptsModel._preparePlansForLoader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_vscript_config.schemas.ArenaVScriptsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/arena_vscript_config/schemas.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_vscript_config.schemas.ArenaVScriptsModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_vscript_config.schemas.ArenaVScriptsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/arena_vscript_config/schemas.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_vscript_config.schemas.ArenaVScriptsModel.getPlansForLoader

- Kind: method
- Signature: (self, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_vscript_config.schemas.ArenaVScriptsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "aspect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/arena_vscript_config/schemas.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_vscript_config.schemas.AspectVScriptsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_reprArgs", 
    "plan"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### arena_vscript_config.schemas.AspectVScriptsModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_vscript_config.schemas.AspectVScriptsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/arena_vscript_config/schemas.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_vscript_config.schemas.BattleTypesModel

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

### arena_vscript_config.schemas.BattleTypesModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_vscript_config.schemas.BattleTypesModel", 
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

### arena_vscript_config.schemas.BattleTypesModel.isSuitableForBattleType

- Kind: method
- Signature: (self, arenaBonusType, gameplayName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_vscript_config.schemas.BattleTypesModel", 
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

### arena_vscript_config.schemas.BattleTypesSchema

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

### arena_vscript_config.schemas.ConfigModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getPlansForLoader", 
    "visualScript"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### arena_vscript_config.schemas.ConfigModel.getPlansForLoader

- Kind: method
- Signature: (self, aspect, arenaBonusType, gameplayName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_vscript_config.schemas.ConfigModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "aspect", 
      "arenaBonusType", 
      "gameplayName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/arena_vscript_config/schemas.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_vscript_config.schemas.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### arena_vscript_config.schemas.Schema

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

### arena_vscript_config.schemas.Schema._deserialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_vscript_config.schemas.Schema", 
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

### arena_vscript_config.schemas.Schema._serialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_vscript_config.schemas.Schema", 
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

### arena_vscript_config.schemas.Schema.deserialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_vscript_config.schemas.Schema", 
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

### arena_vscript_config.schemas.Schema.serialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_vscript_config.schemas.Schema", 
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

### arena_vscript_config.schemas.VScriptModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_reprArgs", 
    "name", 
    "param", 
    "planId"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### arena_vscript_config.schemas.VScriptModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_vscript_config.schemas.VScriptModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/arena_vscript_config/schemas.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_vscript_config.schemas.VScriptParamModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_reprArgs", 
    "name", 
    "value"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### arena_vscript_config.schemas.VScriptParamModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_vscript_config.schemas.VScriptParamModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/arena_vscript_config/schemas.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_vscript_config.schemas._arenaVScriptSchema

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "dict2model.extensions.battle_type.BattleTypesSchema"
}

### arena_vscript_config.schemas._defaultAspectVScriptModel

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/arena_vscript_config/schemas.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_vscript_config.schemas._getCurrentAspect

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/arena_vscript_config/schemas.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_vscript_config.schemas._validateAnyPlanGiven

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
    "filename": "scripts/common/arena_vscript_config/schemas.py", 
    "first_line": 124, 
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

- arena_vscript_config.schemas.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_vscript_config.schemas.ArenaVScriptsModel — DECLARES_METHOD → arena_vscript_config.schemas.ArenaVScriptsModel._preparePlansForLoader (Runtime class dictionary)
- arena_vscript_config.schemas.ArenaVScriptsModel — DECLARES_METHOD → arena_vscript_config.schemas.ArenaVScriptsModel._reprArgs (Runtime class dictionary)
- arena_vscript_config.schemas.ArenaVScriptsModel — DECLARES_METHOD → arena_vscript_config.schemas.ArenaVScriptsModel.getPlansForLoader (Runtime class dictionary)
- arena_vscript_config.schemas.ArenaVScriptsModel — INHERITS → dict2model.extensions.battle_type.BattleTypesModel (Runtime class __bases__)
- arena_vscript_config.schemas.AspectVScriptsModel — DECLARES_METHOD → arena_vscript_config.schemas.AspectVScriptsModel._reprArgs (Runtime class dictionary)
- arena_vscript_config.schemas.AspectVScriptsModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- arena_vscript_config.schemas.BattleTypesModel — DECLARES_METHOD → arena_vscript_config.schemas.BattleTypesModel._reprArgs (Runtime class dictionary)
- arena_vscript_config.schemas.BattleTypesModel — DECLARES_METHOD → arena_vscript_config.schemas.BattleTypesModel.isSuitableForBattleType (Runtime class dictionary)
- arena_vscript_config.schemas.BattleTypesModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- arena_vscript_config.schemas.BattleTypesSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- arena_vscript_config.schemas.ConfigModel — DECLARES_METHOD → arena_vscript_config.schemas.ConfigModel.getPlansForLoader (Runtime class dictionary)
- arena_vscript_config.schemas.ConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- arena_vscript_config.schemas.Schema — DECLARES_METHOD → arena_vscript_config.schemas.Schema._deserialize (Runtime class dictionary)
- arena_vscript_config.schemas.Schema — DECLARES_METHOD → arena_vscript_config.schemas.Schema._serialize (Runtime class dictionary)
- arena_vscript_config.schemas.Schema — DECLARES_METHOD → arena_vscript_config.schemas.Schema.deserialize (Runtime class dictionary)
- arena_vscript_config.schemas.Schema — DECLARES_METHOD → arena_vscript_config.schemas.Schema.serialize (Runtime class dictionary)
- arena_vscript_config.schemas.Schema — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- arena_vscript_config.schemas.VScriptModel — DECLARES_METHOD → arena_vscript_config.schemas.VScriptModel._reprArgs (Runtime class dictionary)
- arena_vscript_config.schemas.VScriptModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- arena_vscript_config.schemas.VScriptParamModel — DECLARES_METHOD → arena_vscript_config.schemas.VScriptParamModel._reprArgs (Runtime class dictionary)
- arena_vscript_config.schemas.VScriptParamModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- arena_vscript_config.schemas — EXPOSES_RUNTIME_INSTANCE → dict2model.extensions.battle_type.BattleTypesSchema (Instance found in module global namespace)
- arena_vscript_config.schemas — IMPORTS → dict2model.fields (Runtime module namespace reference)
- arena_vscript_config.schemas — IMPORTS → dict2model.models (Runtime module namespace reference)
- arena_vscript_config.schemas — IMPORTS → dict2model.validate (Runtime module namespace reference)
- arena_vscript_config.schemas — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:30Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 27 relationships.
