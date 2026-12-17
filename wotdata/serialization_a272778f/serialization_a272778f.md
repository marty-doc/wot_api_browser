# serialization runtime API

- Module: serialization
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:11Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### serialization

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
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
  "attribute_count": 5, 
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
  "owner_class": "serialization.ComponentBinDeserializer", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "itemType", 
      "k", 
      "path", 
      "next", 
      "wanted"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/component_bin_deserializer.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.ComponentBinDeserializer._ComponentBinDeserializer__decodeCustomType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.ComponentBinDeserializer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemType", 
      "path", 
      "wanted"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/serialization/component_bin_deserializer.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.ComponentBinDeserializer._ComponentBinDeserializer__decodeString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.ComponentBinDeserializer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/component_bin_deserializer.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.ComponentBinDeserializer.decode

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.ComponentBinDeserializer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/component_bin_deserializer.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.ComponentBinDeserializer.hasItem

- Kind: method
- Signature: (self, data, path, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.ComponentBinDeserializer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "data", 
      "path", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/component_bin_deserializer.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.ComponentBinSerializer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "serialization.ComponentBinSerializer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "itemType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/component_bin_serializer.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.ComponentBinSerializer._ComponentBinSerializer__serializeArray

- Kind: method
- Signature: (self, value, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.ComponentBinSerializer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "itemType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/component_bin_serializer.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.ComponentBinSerializer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "obj"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/component_bin_serializer.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.ComponentBinSerializer._ComponentBinSerializer__serializeString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.ComponentBinSerializer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/component_bin_serializer.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.ComponentBinSerializer.serialize

- Kind: method
- Signature: (self, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.ComponentBinSerializer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "target"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/component_bin_serializer.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.ComponentXmlDeserializer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "serialization.ComponentXmlDeserializer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemType", 
      "ctx", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/component_xml_deserializer.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeCustomType

- Kind: method
- Signature: (self, customType, ctx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.ComponentXmlDeserializer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "customType", 
      "ctx", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/component_xml_deserializer.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeEnum

- Kind: method
- Signature: (self, value, enum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.ComponentXmlDeserializer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "enum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/component_xml_deserializer.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.ComponentXmlDeserializer.decode

- Kind: method
- Signature: (self, itemType, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.ComponentXmlDeserializer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemType", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/component_xml_deserializer.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.EmptyComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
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

### serialization.FieldType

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

### serialization.FieldType._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.FieldType", 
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

### serialization.FieldType._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new FieldType object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "serialization.FieldType", 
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

### serialization.FieldType._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new FieldType object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "serialization.FieldType", 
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

### serialization.FoundItemException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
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
  "attribute_count": 9, 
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
  "owner_class": "serialization.SerializableComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "ignoreFlags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/serializable_component.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.SerializableComponent._SerializableComponent__writeStr

- Kind: method
- Signature: (self, stream)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.SerializableComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stream"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/serializable_component.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.SerializableComponent.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.SerializableComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/serializable_component.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.SerializableComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.SerializableComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/serializable_component.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.SerializableComponent.to_dict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.SerializableComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/serializable_component.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.SerializableComponent.weak_eq

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.SerializableComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/serializable_component.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.SerializationException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/serialization/field.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.arrayField

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "itemType", 
      "default", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "FieldFlags.NONE"
    ], 
    "filename": "scripts/common/serialization/field.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.customArrayField

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "customType", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/serialization/field.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.customFieldType

- Kind: function
- Signature: (customType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "customType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/field.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.intArrayField

- Kind: function
- Signature: (default=, flags=FieldFlags.NONE)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "default", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "FieldFlags.NONE"
    ], 
    "filename": "scripts/common/serialization/field.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.intField

- Kind: function
- Signature: (default=0, nonXml=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "default", 
      "nonXml"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "False"
    ], 
    "filename": "scripts/common/serialization/field.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.makeCompDescr

- Kind: function
- Signature: (customizationItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "customizationItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/utils.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.optionsEnumField

- Kind: function
- Signature: (default=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/serialization/field.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.parseCompDescr

- Kind: function
- Signature: (CUSTOMIZATION_CLASSES, customizationElementCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "CUSTOMIZATION_CLASSES", 
      "customizationElementCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/utils.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.strField

- Kind: function
- Signature: (default=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/serialization/field.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.xmlOnlyApplyAreaEnumField

- Kind: function
- Signature: (default=0, flags=FieldFlags.NONE)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "default", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "FieldFlags.NONE"
    ], 
    "filename": "scripts/common/serialization/field.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.xmlOnlyFloatArrayField

- Kind: function
- Signature: (default=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/serialization/field.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.xmlOnlyFloatField

- Kind: function
- Signature: (default=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/serialization/field.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.xmlOnlyIntField

- Kind: function
- Signature: (default=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/serialization/field.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.xmlOnlyTagsField

- Kind: function
- Signature: (default=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/serialization/field.py", 
    "first_line": 56, 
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

- 2026-12-17T13:12:11Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 45 relationships.
