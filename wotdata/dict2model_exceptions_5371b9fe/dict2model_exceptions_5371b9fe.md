# dict2model.exceptions runtime API

- Module: dict2model.exceptions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:58Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### dict2model.exceptions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "AccessToFieldDeniedError", 
    "CumulativeIterableValidationError", 
    "SoftException", 
    "ValidationError", 
    "ValidationErrorMessage", 
    "absolute_import", 
    "pprint", 
    "typing", 
    "utils"
  ]
}

### dict2model.exceptions.AccessToFieldDeniedError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### dict2model.exceptions.CumulativeIterableValidationError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "dict2model.exceptions.ValidationError"
  ]
}

### dict2model.exceptions.SoftException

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

### dict2model.exceptions.ValidationError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### dict2model.exceptions.ValidationErrorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_data", 
    "_indicator", 
    "_str", 
    "data"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dict2model.exceptions.ValidationErrorMessage.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dict2model.exceptions.ValidationErrorMessage"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- dict2model.exceptions.AccessToFieldDeniedError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- dict2model.exceptions.CumulativeIterableValidationError — INHERITS → dict2model.exceptions.ValidationError (Runtime class __bases__)
- dict2model.exceptions.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- dict2model.exceptions.ValidationErrorMessage — DECLARES_PROPERTY → dict2model.exceptions.ValidationErrorMessage.data (Runtime property descriptor)
- dict2model.exceptions.ValidationErrorMessage — INHERITS → __builtin__.object (Runtime class __bases__)
- dict2model.exceptions.ValidationError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- dict2model.exceptions — IMPORTS → dict2model.utils (Runtime module namespace reference)
- dict2model.exceptions — IMPORTS → pprint (Runtime module namespace reference)
- dict2model.exceptions — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:10Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 9 relationships.
