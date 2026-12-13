# serialization.component_bin_deserializer runtime API

- Module: serialization.component_bin_deserializer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:52Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### serialization.component_bin_deserializer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ComponentBinDeserializer", 
    "Dict", 
    "FastBytesIO", 
    "FieldFlags", 
    "FieldTypes", 
    "FoundItemException", 
    "IS_EDITOR", 
    "SerializableComponent", 
    "SerializationException", 
    "Type", 
    "absolute_import", 
    "iteritems", 
    "varint", 
    "xrange"
  ]
}

### serialization.component_bin_deserializer.ComponentBinDeserializer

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

### serialization.component_bin_deserializer.ComponentBinDeserializer._ComponentBinDeserializer__decodeArray

- Kind: method
- Signature: (self, itemType, k, path, next, wanted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.component_bin_deserializer.ComponentBinDeserializer"
}

### serialization.component_bin_deserializer.ComponentBinDeserializer._ComponentBinDeserializer__decodeCustomType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.component_bin_deserializer.ComponentBinDeserializer"
}

### serialization.component_bin_deserializer.ComponentBinDeserializer._ComponentBinDeserializer__decodeString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.component_bin_deserializer.ComponentBinDeserializer"
}

### serialization.component_bin_deserializer.ComponentBinDeserializer.decode

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.component_bin_deserializer.ComponentBinDeserializer"
}

### serialization.component_bin_deserializer.ComponentBinDeserializer.hasItem

- Kind: method
- Signature: (self, data, path, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.component_bin_deserializer.ComponentBinDeserializer"
}

### serialization.component_bin_deserializer.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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

### serialization.component_bin_deserializer.FastBytesIO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

StringIO([s]) -- Return a StringIO-like stream for reading or writing

Attributes JSON:
{
  "callable": true
}

### serialization.component_bin_deserializer.FieldFlags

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

### serialization.component_bin_deserializer.FieldTypes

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

### serialization.component_bin_deserializer.FoundItemException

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

### serialization.component_bin_deserializer.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### serialization.component_bin_deserializer.SerializableComponent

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

### serialization.component_bin_deserializer.SerializableComponent._SerializableComponent__eq

- Kind: method
- Signature: (self, other, ignoreFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.component_bin_deserializer.SerializableComponent"
}

### serialization.component_bin_deserializer.SerializableComponent._SerializableComponent__writeStr

- Kind: method
- Signature: (self, stream)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.component_bin_deserializer.SerializableComponent"
}

### serialization.component_bin_deserializer.SerializableComponent.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.component_bin_deserializer.SerializableComponent"
}

### serialization.component_bin_deserializer.SerializableComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.component_bin_deserializer.SerializableComponent"
}

### serialization.component_bin_deserializer.SerializableComponent.to_dict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.component_bin_deserializer.SerializableComponent"
}

### serialization.component_bin_deserializer.SerializableComponent.weak_eq

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.component_bin_deserializer.SerializableComponent"
}

### serialization.component_bin_deserializer.SerializationException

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

### serialization.component_bin_deserializer.Type

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Generic"
  ]
}

### serialization.component_bin_deserializer.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serialization.component_bin_deserializer.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- serialization.component_bin_deserializer.ComponentBinDeserializer — DECLARES_METHOD → serialization.component_bin_deserializer.ComponentBinDeserializer._ComponentBinDeserializer__decodeArray (Runtime class dictionary)
- serialization.component_bin_deserializer.ComponentBinDeserializer — DECLARES_METHOD → serialization.component_bin_deserializer.ComponentBinDeserializer._ComponentBinDeserializer__decodeCustomType (Runtime class dictionary)
- serialization.component_bin_deserializer.ComponentBinDeserializer — DECLARES_METHOD → serialization.component_bin_deserializer.ComponentBinDeserializer._ComponentBinDeserializer__decodeString (Runtime class dictionary)
- serialization.component_bin_deserializer.ComponentBinDeserializer — DECLARES_METHOD → serialization.component_bin_deserializer.ComponentBinDeserializer.decode (Runtime class dictionary)
- serialization.component_bin_deserializer.ComponentBinDeserializer — DECLARES_METHOD → serialization.component_bin_deserializer.ComponentBinDeserializer.hasItem (Runtime class dictionary)
- serialization.component_bin_deserializer.ComponentBinDeserializer — INHERITS → __builtin__.object (Runtime class __bases__)
- serialization.component_bin_deserializer.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- serialization.component_bin_deserializer.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- serialization.component_bin_deserializer.FieldFlags — INHERITS → enum.IntEnum (Runtime class __bases__)
- serialization.component_bin_deserializer.FieldTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- serialization.component_bin_deserializer.FoundItemException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- serialization.component_bin_deserializer.SerializableComponent — DECLARES_METHOD → serialization.component_bin_deserializer.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- serialization.component_bin_deserializer.SerializableComponent — DECLARES_METHOD → serialization.component_bin_deserializer.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- serialization.component_bin_deserializer.SerializableComponent — DECLARES_METHOD → serialization.component_bin_deserializer.SerializableComponent.copy (Runtime class dictionary)
- serialization.component_bin_deserializer.SerializableComponent — DECLARES_METHOD → serialization.component_bin_deserializer.SerializableComponent.isFilled (Runtime class dictionary)
- serialization.component_bin_deserializer.SerializableComponent — DECLARES_METHOD → serialization.component_bin_deserializer.SerializableComponent.to_dict (Runtime class dictionary)
- serialization.component_bin_deserializer.SerializableComponent — DECLARES_METHOD → serialization.component_bin_deserializer.SerializableComponent.weak_eq (Runtime class dictionary)
- serialization.component_bin_deserializer.SerializableComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- serialization.component_bin_deserializer.SerializationException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- serialization.component_bin_deserializer.Type — INHERITS → typing.Generic (Runtime class __bases__)
- serialization.component_bin_deserializer.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- serialization.component_bin_deserializer — IMPORTS → varint (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:52Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 22 relationships.
