# serialization.definitions runtime API

- Module: serialization.definitions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:12Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### serialization.definitions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FieldFlags", 
    "FieldType", 
    "FieldTypes", 
    "IS_EDITOR", 
    "absolute_import", 
    "enum", 
    "namedtuple"
  ]
}

### serialization.definitions.FieldFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DEPRECATED", 
    "NONE", 
    "NON_BIN", 
    "NON_SERIALIZABLE", 
    "NON_XML", 
    "SAVE_AS_EDITOR_ONLY", 
    "SAVE_AS_STRING", 
    "WEAK_EQUAL_IGNORED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### serialization.definitions.FieldType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

FieldType(type, default, flags)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "default", 
    "flags", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### serialization.definitions.FieldType._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.definitions.FieldType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.definitions.FieldType._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new FieldType object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "serialization.definitions.FieldType", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.definitions.FieldType._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new FieldType object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "serialization.definitions.FieldType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### serialization.definitions.FieldType.default

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serialization.definitions.FieldType"
}

### serialization.definitions.FieldType.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serialization.definitions.FieldType"
}

### serialization.definitions.FieldType.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serialization.definitions.FieldType"
}

### serialization.definitions.FieldTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "APPLY_AREA_ENUM", 
    "CUSTOM_TYPE_OFFSET", 
    "FLOAT", 
    "OPTIONS_ENUM", 
    "STRING", 
    "TAGS", 
    "TYPED_ARRAY", 
    "VARINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### serialization.definitions.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### serialization.definitions.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- serialization.definitions.FieldFlags — INHERITS → enum.IntEnum (Runtime class __bases__)
- serialization.definitions.FieldTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- serialization.definitions.FieldType — DECLARES_METHOD → serialization.definitions.FieldType._asdict (Runtime class dictionary)
- serialization.definitions.FieldType — DECLARES_METHOD → serialization.definitions.FieldType._make (Runtime class dictionary)
- serialization.definitions.FieldType — DECLARES_METHOD → serialization.definitions.FieldType._replace (Runtime class dictionary)
- serialization.definitions.FieldType — DECLARES_PROPERTY → serialization.definitions.FieldType.default (Runtime property descriptor)
- serialization.definitions.FieldType — DECLARES_PROPERTY → serialization.definitions.FieldType.flags (Runtime property descriptor)
- serialization.definitions.FieldType — DECLARES_PROPERTY → serialization.definitions.FieldType.type (Runtime property descriptor)
- serialization.definitions.FieldType — INHERITS → __builtin__.tuple (Runtime class __bases__)
- serialization.definitions — IMPORTS → enum (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:12Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 10 relationships.
