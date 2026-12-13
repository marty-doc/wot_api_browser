# serialization runtime API

- Module: serialization
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:52Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### serialization

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "ComponentBinDeserializer", 
    "ComponentBinSerializer", 
    "ComponentXmlDeserializer", 
    "EmptyComponent", 
    "FieldFlags", 
    "FieldType", 
    "FieldTypes", 
    "FoundItemException", 
    "SerializableComponent", 
    "SerializationException", 
    "absolute_import", 
    "applyAreaEnumField", 
    "arrayField", 
    "component_bin_deserializer", 
    "component_bin_serializer", 
    "component_xml_deserializer", 
    "components", 
    "customArrayField", 
    "customFieldType", 
    "definitions", 
    "exceptions", 
    "field", 
    "intArrayField", 
    "intField", 
    "makeCompDescr", 
    "optionsEnumField", 
    "parseCompDescr", 
    "serializable_component", 
    "strField", 
    "utils", 
    "xmlOnlyApplyAreaEnumField", 
    "xmlOnlyFloatArrayField", 
    "xmlOnlyFloatField", 
    "xmlOnlyIntField", 
    "xmlOnlyTagsField"
  ]
}

### serialization.ComponentBinDeserializer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ComponentBinDeserializer__decodeArray", 
    "_ComponentBinDeserializer__decodeCustomType", 
    "_ComponentBinDeserializer__decodeString", 
    "decode", 
    "hasItem"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### serialization.ComponentBinDeserializer._ComponentBinDeserializer__decodeArray

- Kind: method
- Signature: (self, itemType, k, path, next, wanted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.ComponentBinDeserializer"
}

### serialization.ComponentBinDeserializer._ComponentBinDeserializer__decodeCustomType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.ComponentBinDeserializer"
}

### serialization.ComponentBinDeserializer._ComponentBinDeserializer__decodeString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.ComponentBinDeserializer"
}

### serialization.ComponentBinDeserializer.decode

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.ComponentBinDeserializer"
}

### serialization.ComponentBinDeserializer.hasItem

- Kind: method
- Signature: (self, data, path, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.ComponentBinDeserializer"
}

### serialization.ComponentBinSerializer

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

### serialization.ComponentBinSerializer._ComponentBinSerializer__serialize

- Kind: method
- Signature: (self, value, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.ComponentBinSerializer"
}

### serialization.ComponentBinSerializer._ComponentBinSerializer__serializeArray

- Kind: method
- Signature: (self, value, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.ComponentBinSerializer"
}

### serialization.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.ComponentBinSerializer"
}

### serialization.ComponentBinSerializer._ComponentBinSerializer__serializeString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.ComponentBinSerializer"
}

### serialization.ComponentBinSerializer.serialize

- Kind: method
- Signature: (self, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.ComponentBinSerializer"
}

### serialization.ComponentXmlDeserializer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ComponentXmlDeserializer__decodeArray", 
    "_ComponentXmlDeserializer__decodeCustomType", 
    "_ComponentXmlDeserializer__decodeEnum", 
    "customTypes", 
    "decode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### serialization.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeArray

- Kind: method
- Signature: (self, itemType, ctx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.ComponentXmlDeserializer"
}

### serialization.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeCustomType

- Kind: method
- Signature: (self, customType, ctx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.ComponentXmlDeserializer"
}

### serialization.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeEnum

- Kind: method
- Signature: (self, value, enum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.ComponentXmlDeserializer"
}

### serialization.ComponentXmlDeserializer.decode

- Kind: method
- Signature: (self, itemType, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.ComponentXmlDeserializer"
}

### serialization.EmptyComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

### serialization.FieldFlags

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

### serialization.FieldType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

FieldType(type, default, flags)

Attributes JSON:
{
  "attribute_count": 15, 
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

### serialization.FieldType._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.FieldType"
}

### serialization.FieldType._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new FieldType object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "serialization.FieldType"
}

### serialization.FieldType._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new FieldType object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "serialization.FieldType"
}

### serialization.FieldType.default

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serialization.FieldType"
}

### serialization.FieldType.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serialization.FieldType"
}

### serialization.FieldType.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serialization.FieldType"
}

### serialization.FieldTypes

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

### serialization.FoundItemException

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

### serialization.SerializableComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_SerializableComponent__eq", 
    "_SerializableComponent__writeStr", 
    "copy", 
    "customType", 
    "fields", 
    "isFilled", 
    "preview", 
    "to_dict", 
    "weak_eq"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### serialization.SerializableComponent._SerializableComponent__eq

- Kind: method
- Signature: (self, other, ignoreFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.SerializableComponent"
}

### serialization.SerializableComponent._SerializableComponent__writeStr

- Kind: method
- Signature: (self, stream)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.SerializableComponent"
}

### serialization.SerializableComponent.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.SerializableComponent"
}

### serialization.SerializableComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.SerializableComponent"
}

### serialization.SerializableComponent.to_dict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.SerializableComponent"
}

### serialization.SerializableComponent.weak_eq

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.SerializableComponent"
}

### serialization.SerializationException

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

### serialization.applyAreaEnumField

- Kind: function
- Signature: (default=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serialization.arrayField

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serialization.customArrayField

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serialization.customFieldType

- Kind: function
- Signature: (customType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serialization.intArrayField

- Kind: function
- Signature: (default=, flags=FieldFlags.NONE)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serialization.intField

- Kind: function
- Signature: (default=0, nonXml=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serialization.makeCompDescr

- Kind: function
- Signature: (customizationItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serialization.optionsEnumField

- Kind: function
- Signature: (default=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serialization.parseCompDescr

- Kind: function
- Signature: (CUSTOMIZATION_CLASSES, customizationElementCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serialization.strField

- Kind: function
- Signature: (default=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serialization.xmlOnlyApplyAreaEnumField

- Kind: function
- Signature: (default=0, flags=FieldFlags.NONE)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serialization.xmlOnlyFloatArrayField

- Kind: function
- Signature: (default=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serialization.xmlOnlyFloatField

- Kind: function
- Signature: (default=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serialization.xmlOnlyIntField

- Kind: function
- Signature: (default=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serialization.xmlOnlyTagsField

- Kind: function
- Signature: (default=())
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

- serialization.ComponentBinDeserializer — DECLARES_METHOD → serialization.ComponentBinDeserializer._ComponentBinDeserializer__decodeArray (Runtime class dictionary)
- serialization.ComponentBinDeserializer — DECLARES_METHOD → serialization.ComponentBinDeserializer._ComponentBinDeserializer__decodeCustomType (Runtime class dictionary)
- serialization.ComponentBinDeserializer — DECLARES_METHOD → serialization.ComponentBinDeserializer._ComponentBinDeserializer__decodeString (Runtime class dictionary)
- serialization.ComponentBinDeserializer — DECLARES_METHOD → serialization.ComponentBinDeserializer.decode (Runtime class dictionary)
- serialization.ComponentBinDeserializer — DECLARES_METHOD → serialization.ComponentBinDeserializer.hasItem (Runtime class dictionary)
- serialization.ComponentBinDeserializer — INHERITS → __builtin__.object (Runtime class __bases__)
- serialization.ComponentBinSerializer — DECLARES_METHOD → serialization.ComponentBinSerializer._ComponentBinSerializer__serialize (Runtime class dictionary)
- serialization.ComponentBinSerializer — DECLARES_METHOD → serialization.ComponentBinSerializer._ComponentBinSerializer__serializeArray (Runtime class dictionary)
- serialization.ComponentBinSerializer — DECLARES_METHOD → serialization.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType (Runtime class dictionary)
- serialization.ComponentBinSerializer — DECLARES_METHOD → serialization.ComponentBinSerializer._ComponentBinSerializer__serializeString (Runtime class dictionary)
- serialization.ComponentBinSerializer — DECLARES_METHOD → serialization.ComponentBinSerializer.serialize (Runtime class dictionary)
- serialization.ComponentBinSerializer — INHERITS → __builtin__.object (Runtime class __bases__)
- serialization.ComponentXmlDeserializer — DECLARES_METHOD → serialization.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeArray (Runtime class dictionary)
- serialization.ComponentXmlDeserializer — DECLARES_METHOD → serialization.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeCustomType (Runtime class dictionary)
- serialization.ComponentXmlDeserializer — DECLARES_METHOD → serialization.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeEnum (Runtime class dictionary)
- serialization.ComponentXmlDeserializer — DECLARES_METHOD → serialization.ComponentXmlDeserializer.decode (Runtime class dictionary)
- serialization.ComponentXmlDeserializer — INHERITS → __builtin__.object (Runtime class __bases__)
- serialization.EmptyComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serialization.FieldFlags — INHERITS → enum.IntEnum (Runtime class __bases__)
- serialization.FieldTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- serialization.FieldType — DECLARES_METHOD → serialization.FieldType._asdict (Runtime class dictionary)
- serialization.FieldType — DECLARES_METHOD → serialization.FieldType._make (Runtime class dictionary)
- serialization.FieldType — DECLARES_METHOD → serialization.FieldType._replace (Runtime class dictionary)
- serialization.FieldType — DECLARES_PROPERTY → serialization.FieldType.default (Runtime property descriptor)
- serialization.FieldType — DECLARES_PROPERTY → serialization.FieldType.flags (Runtime property descriptor)
- serialization.FieldType — DECLARES_PROPERTY → serialization.FieldType.type (Runtime property descriptor)
- serialization.FieldType — INHERITS → __builtin__.tuple (Runtime class __bases__)
- serialization.FoundItemException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- serialization.SerializableComponent — DECLARES_METHOD → serialization.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- serialization.SerializableComponent — DECLARES_METHOD → serialization.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- serialization.SerializableComponent — DECLARES_METHOD → serialization.SerializableComponent.copy (Runtime class dictionary)
- serialization.SerializableComponent — DECLARES_METHOD → serialization.SerializableComponent.isFilled (Runtime class dictionary)
- serialization.SerializableComponent — DECLARES_METHOD → serialization.SerializableComponent.to_dict (Runtime class dictionary)
- serialization.SerializableComponent — DECLARES_METHOD → serialization.SerializableComponent.weak_eq (Runtime class dictionary)
- serialization.SerializableComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- serialization.SerializationException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- serialization — IMPORTS → serialization.component_bin_deserializer (Runtime module namespace reference)
- serialization — IMPORTS → serialization.component_bin_serializer (Runtime module namespace reference)
- serialization — IMPORTS → serialization.component_xml_deserializer (Runtime module namespace reference)
- serialization — IMPORTS → serialization.components (Runtime module namespace reference)
- serialization — IMPORTS → serialization.definitions (Runtime module namespace reference)
- serialization — IMPORTS → serialization.exceptions (Runtime module namespace reference)
- serialization — IMPORTS → serialization.field (Runtime module namespace reference)
- serialization — IMPORTS → serialization.serializable_component (Runtime module namespace reference)
- serialization — IMPORTS → serialization.utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:52Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 45 relationships.
