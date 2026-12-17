# holiday_ops_common.configs.objects_config runtime API

- Module: holiday_ops_common.configs.objects_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:03Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### holiday_ops_common.configs.objects_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "Dict", 
    "List", 
    "ObjectDescriptor", 
    "ObjectLevelDescriptor", 
    "ObjectsConfig", 
    "ObjectsConsts", 
    "Optional", 
    "absolute_import", 
    "lmap"
  ]
}

### holiday_ops_common.configs.objects_config.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### holiday_ops_common.configs.objects_config.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### holiday_ops_common.configs.objects_config.ObjectDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getLevels", 
    "getNextLevel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.configs.objects_config.ObjectDescriptor.getLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.objects_config.ObjectDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/objects_config.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.objects_config.ObjectDescriptor.getNextLevel

- Kind: method
- Signature: (self, currentLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.objects_config.ObjectDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/objects_config.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.objects_config.ObjectLevelDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getLevelID", 
    "getLevelPoints", 
    "getLevelPrice", 
    "getLevelToken"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.configs.objects_config.ObjectLevelDescriptor.getLevelID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.objects_config.ObjectLevelDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/objects_config.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.objects_config.ObjectLevelDescriptor.getLevelPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.objects_config.ObjectLevelDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/objects_config.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.objects_config.ObjectLevelDescriptor.getLevelPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.objects_config.ObjectLevelDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/objects_config.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.objects_config.ObjectLevelDescriptor.getLevelToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.objects_config.ObjectLevelDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/objects_config.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.objects_config.ObjectsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getObjectByID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.configs.objects_config.ObjectsConfig.getObjectByID

- Kind: method
- Signature: (self, objectID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.objects_config.ObjectsConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "objectID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/objects_config.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.objects_config.ObjectsConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CONFIG_NAME", 
    "OBJECTS", 
    "OBJECT_LEVELS", 
    "OBJECT_LEVEL_ID", 
    "OBJECT_LEVEL_POINTS", 
    "OBJECT_LEVEL_PRICE", 
    "OBJECT_LEVEL_TOKEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.configs.objects_config.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "map(function, sequence[, sequence, ...]) -> list\n\nReturn a list of the results of applying the function to the items of\nthe argument sequence(s).  If more than one sequence is given, the\nfunction is called with an argument list consisting of the corresponding\nitem of each sequence, substituting None for missing values when not all\nsequences have the same length.  If the function is None, return a list of\nthe items of the sequence (or a list of tuples if more than one sequence).", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops_common.configs.objects_config.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- holiday_ops_common.configs.objects_config.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- holiday_ops_common.configs.objects_config.List — INHERITS → __builtin__.list (Runtime class __bases__)
- holiday_ops_common.configs.objects_config.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- holiday_ops_common.configs.objects_config.ObjectDescriptor — DECLARES_METHOD → holiday_ops_common.configs.objects_config.ObjectDescriptor.getLevels (Runtime class dictionary)
- holiday_ops_common.configs.objects_config.ObjectDescriptor — DECLARES_METHOD → holiday_ops_common.configs.objects_config.ObjectDescriptor.getNextLevel (Runtime class dictionary)
- holiday_ops_common.configs.objects_config.ObjectDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.objects_config.ObjectLevelDescriptor — DECLARES_METHOD → holiday_ops_common.configs.objects_config.ObjectLevelDescriptor.getLevelID (Runtime class dictionary)
- holiday_ops_common.configs.objects_config.ObjectLevelDescriptor — DECLARES_METHOD → holiday_ops_common.configs.objects_config.ObjectLevelDescriptor.getLevelPoints (Runtime class dictionary)
- holiday_ops_common.configs.objects_config.ObjectLevelDescriptor — DECLARES_METHOD → holiday_ops_common.configs.objects_config.ObjectLevelDescriptor.getLevelPrice (Runtime class dictionary)
- holiday_ops_common.configs.objects_config.ObjectLevelDescriptor — DECLARES_METHOD → holiday_ops_common.configs.objects_config.ObjectLevelDescriptor.getLevelToken (Runtime class dictionary)
- holiday_ops_common.configs.objects_config.ObjectLevelDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.objects_config.ObjectsConfig — DECLARES_METHOD → holiday_ops_common.configs.objects_config.ObjectsConfig.getObjectByID (Runtime class dictionary)
- holiday_ops_common.configs.objects_config.ObjectsConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.objects_config.ObjectsConsts — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:03Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 15 relationships.
