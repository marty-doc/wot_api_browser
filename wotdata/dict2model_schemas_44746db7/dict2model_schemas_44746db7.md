# dict2model.schemas runtime API

- Module: dict2model.schemas
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:58Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### dict2model.schemas

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "AccessDeniedField", 
    "Model", 
    "Schema", 
    "SchemaModelType", 
    "SoftException", 
    "ValidationError", 
    "ValidationErrorMessage", 
    "_logger", 
    "absolute_import", 
    "accessDeniedField", 
    "logging", 
    "patched_typing", 
    "traceback", 
    "typing", 
    "validate", 
    "viewitems"
  ]
}

### dict2model.schemas.AccessDeniedField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### dict2model.schemas.Model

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

### dict2model.schemas.Model._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.schemas.Model"
}

### dict2model.schemas.Model.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.schemas.Model"
}

### dict2model.schemas.Schema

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

### dict2model.schemas.Schema._deserialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.schemas.Schema"
}

### dict2model.schemas.Schema._serialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.schemas.Schema"
}

### dict2model.schemas.Schema.deserialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.schemas.Schema"
}

### dict2model.schemas.Schema.serialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.schemas.Schema"
}

### dict2model.schemas.SoftException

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

### dict2model.schemas.ValidationError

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

### dict2model.schemas.ValidationErrorMessage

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

### dict2model.schemas.ValidationErrorMessage.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dict2model.schemas.ValidationErrorMessage"
}

### dict2model.schemas._logger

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

### dict2model.schemas.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- dict2model.schemas.AccessDeniedField — INHERITS → __builtin__.object (Runtime class __bases__)
- dict2model.schemas.Model — DECLARES_METHOD → dict2model.schemas.Model._reprArgs (Runtime class dictionary)
- dict2model.schemas.Model — DECLARES_METHOD → dict2model.schemas.Model.toDict (Runtime class dictionary)
- dict2model.schemas.Model — INHERITS → __builtin__.object (Runtime class __bases__)
- dict2model.schemas.Schema — DECLARES_METHOD → dict2model.schemas.Schema._deserialize (Runtime class dictionary)
- dict2model.schemas.Schema — DECLARES_METHOD → dict2model.schemas.Schema._serialize (Runtime class dictionary)
- dict2model.schemas.Schema — DECLARES_METHOD → dict2model.schemas.Schema.deserialize (Runtime class dictionary)
- dict2model.schemas.Schema — DECLARES_METHOD → dict2model.schemas.Schema.serialize (Runtime class dictionary)
- dict2model.schemas.Schema — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- dict2model.schemas.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- dict2model.schemas.ValidationErrorMessage — DECLARES_PROPERTY → dict2model.schemas.ValidationErrorMessage.data (Runtime property descriptor)
- dict2model.schemas.ValidationErrorMessage — INHERITS → __builtin__.object (Runtime class __bases__)
- dict2model.schemas.ValidationError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- dict2model.schemas — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- dict2model.schemas — IMPORTS → dict2model.validate (Runtime module namespace reference)
- dict2model.schemas — IMPORTS → logging (Runtime module namespace reference)
- dict2model.schemas — IMPORTS → py2to3.patched_typing (Runtime module namespace reference)
- dict2model.schemas — IMPORTS → traceback (Runtime module namespace reference)
- dict2model.schemas — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:11Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 19 relationships.
