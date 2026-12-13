# serialization.serializable_component runtime API

- Module: serialization.serializable_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:53Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### serialization.serializable_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "Any", 
    "FastStringIO", 
    "FieldFlags", 
    "FieldType", 
    "FieldTypes", 
    "Math", 
    "MutableMapping", 
    "OrderedDict", 
    "SerializableComponent", 
    "SerializableComponentChildType", 
    "TypeVar", 
    "absolute_import", 
    "iteritems"
  ]
}

### serialization.serializable_component.FastStringIO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

StringIO([s]) -- Return a StringIO-like stream for reading or writing

Attributes JSON:
{
  "callable": true
}

### serialization.serializable_component.FieldFlags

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

### serialization.serializable_component.FieldType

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

### serialization.serializable_component.FieldType._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.serializable_component.FieldType"
}

### serialization.serializable_component.FieldType._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new FieldType object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "serialization.serializable_component.FieldType"
}

### serialization.serializable_component.FieldType._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new FieldType object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "serialization.serializable_component.FieldType"
}

### serialization.serializable_component.FieldType.default

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serialization.serializable_component.FieldType"
}

### serialization.serializable_component.FieldType.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serialization.serializable_component.FieldType"
}

### serialization.serializable_component.FieldType.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serialization.serializable_component.FieldType"
}

### serialization.serializable_component.FieldTypes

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

### serialization.serializable_component.MutableMapping

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.MutableMapping", 
    "typing.Mapping"
  ]
}

### serialization.serializable_component.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### serialization.serializable_component.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.serializable_component.OrderedDict"
}

### serialization.serializable_component.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.serializable_component.OrderedDict"
}

### serialization.serializable_component.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.serializable_component.OrderedDict"
}

### serialization.serializable_component.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.serializable_component.OrderedDict"
}

### serialization.serializable_component.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.serializable_component.OrderedDict"
}

### serialization.serializable_component.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.serializable_component.OrderedDict"
}

### serialization.serializable_component.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.serializable_component.OrderedDict"
}

### serialization.serializable_component.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.serializable_component.OrderedDict"
}

### serialization.serializable_component.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.serializable_component.OrderedDict"
}

### serialization.serializable_component.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.serializable_component.OrderedDict"
}

### serialization.serializable_component.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.serializable_component.OrderedDict"
}

### serialization.serializable_component.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.serializable_component.OrderedDict"
}

### serialization.serializable_component.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.serializable_component.OrderedDict"
}

### serialization.serializable_component.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.serializable_component.OrderedDict"
}

### serialization.serializable_component.SerializableComponent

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

### serialization.serializable_component.SerializableComponent._SerializableComponent__eq

- Kind: method
- Signature: (self, other, ignoreFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.serializable_component.SerializableComponent"
}

### serialization.serializable_component.SerializableComponent._SerializableComponent__writeStr

- Kind: method
- Signature: (self, stream)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.serializable_component.SerializableComponent"
}

### serialization.serializable_component.SerializableComponent.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.serializable_component.SerializableComponent"
}

### serialization.serializable_component.SerializableComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.serializable_component.SerializableComponent"
}

### serialization.serializable_component.SerializableComponent.to_dict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.serializable_component.SerializableComponent"
}

### serialization.serializable_component.SerializableComponent.weak_eq

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.serializable_component.SerializableComponent"
}

### serialization.serializable_component.TypeVar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_get_type_vars"
  ], 
  "bases": [
    "typing._TypingBase"
  ]
}

### serialization.serializable_component.TypeVar._get_type_vars

- Kind: method
- Signature: (self, tvars)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.serializable_component.TypeVar"
}

### serialization.serializable_component.iteritems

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

- serialization.serializable_component.FieldFlags — INHERITS → enum.IntEnum (Runtime class __bases__)
- serialization.serializable_component.FieldTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- serialization.serializable_component.FieldType — DECLARES_METHOD → serialization.serializable_component.FieldType._asdict (Runtime class dictionary)
- serialization.serializable_component.FieldType — DECLARES_METHOD → serialization.serializable_component.FieldType._make (Runtime class dictionary)
- serialization.serializable_component.FieldType — DECLARES_METHOD → serialization.serializable_component.FieldType._replace (Runtime class dictionary)
- serialization.serializable_component.FieldType — DECLARES_PROPERTY → serialization.serializable_component.FieldType.default (Runtime property descriptor)
- serialization.serializable_component.FieldType — DECLARES_PROPERTY → serialization.serializable_component.FieldType.flags (Runtime property descriptor)
- serialization.serializable_component.FieldType — DECLARES_PROPERTY → serialization.serializable_component.FieldType.type (Runtime property descriptor)
- serialization.serializable_component.FieldType — INHERITS → __builtin__.tuple (Runtime class __bases__)
- serialization.serializable_component.MutableMapping — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- serialization.serializable_component.MutableMapping — INHERITS → typing.Mapping (Runtime class __bases__)
- serialization.serializable_component.OrderedDict — DECLARES_METHOD → serialization.serializable_component.OrderedDict.clear (Runtime class dictionary)
- serialization.serializable_component.OrderedDict — DECLARES_METHOD → serialization.serializable_component.OrderedDict.copy (Runtime class dictionary)
- serialization.serializable_component.OrderedDict — DECLARES_METHOD → serialization.serializable_component.OrderedDict.fromkeys (Runtime class dictionary)
- serialization.serializable_component.OrderedDict — DECLARES_METHOD → serialization.serializable_component.OrderedDict.items (Runtime class dictionary)
- serialization.serializable_component.OrderedDict — DECLARES_METHOD → serialization.serializable_component.OrderedDict.iteritems (Runtime class dictionary)
- serialization.serializable_component.OrderedDict — DECLARES_METHOD → serialization.serializable_component.OrderedDict.iterkeys (Runtime class dictionary)
- serialization.serializable_component.OrderedDict — DECLARES_METHOD → serialization.serializable_component.OrderedDict.itervalues (Runtime class dictionary)
- serialization.serializable_component.OrderedDict — DECLARES_METHOD → serialization.serializable_component.OrderedDict.keys (Runtime class dictionary)
- serialization.serializable_component.OrderedDict — DECLARES_METHOD → serialization.serializable_component.OrderedDict.move_to_end (Runtime class dictionary)
- serialization.serializable_component.OrderedDict — DECLARES_METHOD → serialization.serializable_component.OrderedDict.pop (Runtime class dictionary)
- serialization.serializable_component.OrderedDict — DECLARES_METHOD → serialization.serializable_component.OrderedDict.popitem (Runtime class dictionary)
- serialization.serializable_component.OrderedDict — DECLARES_METHOD → serialization.serializable_component.OrderedDict.setdefault (Runtime class dictionary)
- serialization.serializable_component.OrderedDict — DECLARES_METHOD → serialization.serializable_component.OrderedDict.update (Runtime class dictionary)
- serialization.serializable_component.OrderedDict — DECLARES_METHOD → serialization.serializable_component.OrderedDict.values (Runtime class dictionary)
- serialization.serializable_component.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- serialization.serializable_component.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- serialization.serializable_component.SerializableComponent — DECLARES_METHOD → serialization.serializable_component.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- serialization.serializable_component.SerializableComponent — DECLARES_METHOD → serialization.serializable_component.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- serialization.serializable_component.SerializableComponent — DECLARES_METHOD → serialization.serializable_component.SerializableComponent.copy (Runtime class dictionary)
- serialization.serializable_component.SerializableComponent — DECLARES_METHOD → serialization.serializable_component.SerializableComponent.isFilled (Runtime class dictionary)
- serialization.serializable_component.SerializableComponent — DECLARES_METHOD → serialization.serializable_component.SerializableComponent.to_dict (Runtime class dictionary)
- serialization.serializable_component.SerializableComponent — DECLARES_METHOD → serialization.serializable_component.SerializableComponent.weak_eq (Runtime class dictionary)
- serialization.serializable_component.SerializableComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- serialization.serializable_component.TypeVar — DECLARES_METHOD → serialization.serializable_component.TypeVar._get_type_vars (Runtime class dictionary)
- serialization.serializable_component.TypeVar — INHERITS → typing._TypingBase (Runtime class __bases__)
- serialization.serializable_component — IMPORTS → Math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:53Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 37 relationships.
