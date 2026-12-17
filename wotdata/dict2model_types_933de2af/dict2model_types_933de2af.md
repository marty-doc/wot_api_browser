# dict2model.types runtime API

- Module: dict2model.types
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:05Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### dict2model.types

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "Model", 
    "SchemaModelClassesType", 
    "TFilter", 
    "TFilterParams", 
    "Validator", 
    "ValidatorType", 
    "ValidatorsType", 
    "_ModelClassType", 
    "absolute_import", 
    "typing"
  ]
}

### dict2model.types.Model

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_reprArgs", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dict2model.types.Model._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.types.Model", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/models.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.types.Model.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.types.Model", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/models.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.types.TFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Callable", 
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

### dict2model.types.Validator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_reprArgs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dict2model.types.Validator._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.types.Validator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/validate.py", 
    "first_line": 58, 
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

- dict2model.types.Model — DECLARES_METHOD → dict2model.types.Model._reprArgs (Runtime class dictionary)
- dict2model.types.Model — DECLARES_METHOD → dict2model.types.Model.toDict (Runtime class dictionary)
- dict2model.types.Model — INHERITS → __builtin__.object (Runtime class __bases__)
- dict2model.types.TFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- dict2model.types.TFilter — INHERITS → _abcoll.Callable (Runtime class __bases__)
- dict2model.types.TFilter — INHERITS → typing.Callable (Runtime class __bases__)
- dict2model.types.Validator — DECLARES_METHOD → dict2model.types.Validator._reprArgs (Runtime class dictionary)
- dict2model.types.Validator — INHERITS → __builtin__.object (Runtime class __bases__)
- dict2model.types — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:05Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 9 relationships.
