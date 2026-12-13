# serialization.component_bin_serializer runtime API

- Module: serialization.component_bin_serializer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:52Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### serialization.component_bin_serializer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ComponentBinSerializer", 
    "FieldFlags", 
    "FieldTypes", 
    "IS_EDITOR", 
    "SerializationException", 
    "absolute_import", 
    "iteritems", 
    "varint"
  ]
}

### serialization.component_bin_serializer.ComponentBinSerializer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ComponentBinSerializer__serialize", 
    "_ComponentBinSerializer__serializeArray", 
    "_ComponentBinSerializer__serializeCustomType", 
    "_ComponentBinSerializer__serializeString", 
    "serialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### serialization.component_bin_serializer.ComponentBinSerializer._ComponentBinSerializer__serialize

- Kind: method
- Signature: (self, value, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.component_bin_serializer.ComponentBinSerializer"
}

### serialization.component_bin_serializer.ComponentBinSerializer._ComponentBinSerializer__serializeArray

- Kind: method
- Signature: (self, value, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.component_bin_serializer.ComponentBinSerializer"
}

### serialization.component_bin_serializer.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.component_bin_serializer.ComponentBinSerializer"
}

### serialization.component_bin_serializer.ComponentBinSerializer._ComponentBinSerializer__serializeString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.component_bin_serializer.ComponentBinSerializer"
}

### serialization.component_bin_serializer.ComponentBinSerializer.serialize

- Kind: method
- Signature: (self, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.component_bin_serializer.ComponentBinSerializer"
}

### serialization.component_bin_serializer.FieldFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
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

### serialization.component_bin_serializer.FieldTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### serialization.component_bin_serializer.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### serialization.component_bin_serializer.SerializationException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### serialization.component_bin_serializer.iteritems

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

- serialization.component_bin_serializer.ComponentBinSerializer — DECLARES_METHOD → serialization.component_bin_serializer.ComponentBinSerializer._ComponentBinSerializer__serialize (Runtime class dictionary)
- serialization.component_bin_serializer.ComponentBinSerializer — DECLARES_METHOD → serialization.component_bin_serializer.ComponentBinSerializer._ComponentBinSerializer__serializeArray (Runtime class dictionary)
- serialization.component_bin_serializer.ComponentBinSerializer — DECLARES_METHOD → serialization.component_bin_serializer.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType (Runtime class dictionary)
- serialization.component_bin_serializer.ComponentBinSerializer — DECLARES_METHOD → serialization.component_bin_serializer.ComponentBinSerializer._ComponentBinSerializer__serializeString (Runtime class dictionary)
- serialization.component_bin_serializer.ComponentBinSerializer — DECLARES_METHOD → serialization.component_bin_serializer.ComponentBinSerializer.serialize (Runtime class dictionary)
- serialization.component_bin_serializer.ComponentBinSerializer — INHERITS → __builtin__.object (Runtime class __bases__)
- serialization.component_bin_serializer.FieldFlags — INHERITS → enum.IntEnum (Runtime class __bases__)
- serialization.component_bin_serializer.FieldTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- serialization.component_bin_serializer.SerializationException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- serialization.component_bin_serializer — IMPORTS → varint (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:52Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 10 relationships.
