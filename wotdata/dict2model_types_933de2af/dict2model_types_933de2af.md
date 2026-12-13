# dict2model.types runtime API

- Module: dict2model.types
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:59Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### dict2model.types

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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
  "attribute_count": 7, 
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
  "owner_class": "dict2model.types.Model"
}

### dict2model.types.Model.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.types.Model"
}

### dict2model.types.TFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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
  "attribute_count": 6, 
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
  "owner_class": "dict2model.types.Validator"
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

- 2026-12-12T22:40:11Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 9 relationships.
