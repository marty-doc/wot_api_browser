# serializable_types.customizations.sequence runtime API

- Module: serializable_types.customizations.sequence
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:50Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### serializable_types.customizations.sequence

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "C11nSerializationTypes", 
    "OrderedDict", 
    "ReflectionMetaclass", 
    "SequenceComponent", 
    "SerializableComponent", 
    "absolute_import", 
    "intField", 
    "with_metaclass"
  ]
}

### serializable_types.customizations.sequence.C11nSerializationTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "DECAL", 
    "DEFAULT", 
    "INSIGNIA", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "SEQUENCE", 
    "STAT_TRACKER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### serializable_types.customizations.sequence.OrderedDict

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

### serializable_types.customizations.sequence.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.sequence.OrderedDict"
}

### serializable_types.customizations.sequence.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.sequence.OrderedDict"
}

### serializable_types.customizations.sequence.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.sequence.OrderedDict"
}

### serializable_types.customizations.sequence.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.sequence.OrderedDict"
}

### serializable_types.customizations.sequence.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.sequence.OrderedDict"
}

### serializable_types.customizations.sequence.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.sequence.OrderedDict"
}

### serializable_types.customizations.sequence.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.sequence.OrderedDict"
}

### serializable_types.customizations.sequence.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.sequence.OrderedDict"
}

### serializable_types.customizations.sequence.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.sequence.OrderedDict"
}

### serializable_types.customizations.sequence.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.sequence.OrderedDict"
}

### serializable_types.customizations.sequence.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.sequence.OrderedDict"
}

### serializable_types.customizations.sequence.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.sequence.OrderedDict"
}

### serializable_types.customizations.sequence.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.sequence.OrderedDict"
}

### serializable_types.customizations.sequence.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.sequence.OrderedDict"
}

### serializable_types.customizations.sequence.ReflectionMetaclass

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

type(object) -> the object's type
type(name, bases, dict) -> a new type

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "mro"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### serializable_types.customizations.sequence.SequenceComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "customType", 
    "fields", 
    "id", 
    "slotId"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

### serializable_types.customizations.sequence.SerializableComponent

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

### serializable_types.customizations.sequence.SerializableComponent._SerializableComponent__eq

- Kind: method
- Signature: (self, other, ignoreFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.sequence.SerializableComponent"
}

### serializable_types.customizations.sequence.SerializableComponent._SerializableComponent__writeStr

- Kind: method
- Signature: (self, stream)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.sequence.SerializableComponent"
}

### serializable_types.customizations.sequence.SerializableComponent.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.sequence.SerializableComponent"
}

### serializable_types.customizations.sequence.SerializableComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.sequence.SerializableComponent"
}

### serializable_types.customizations.sequence.SerializableComponent.to_dict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.sequence.SerializableComponent"
}

### serializable_types.customizations.sequence.SerializableComponent.weak_eq

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.sequence.SerializableComponent"
}

### serializable_types.customizations.sequence.intField

- Kind: function
- Signature: (default=0, nonXml=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serializable_types.customizations.sequence.with_metaclass

- Kind: function
- Signature: (meta, *bases)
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

- serializable_types.customizations.sequence.C11nSerializationTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.sequence.OrderedDict — DECLARES_METHOD → serializable_types.customizations.sequence.OrderedDict.clear (Runtime class dictionary)
- serializable_types.customizations.sequence.OrderedDict — DECLARES_METHOD → serializable_types.customizations.sequence.OrderedDict.copy (Runtime class dictionary)
- serializable_types.customizations.sequence.OrderedDict — DECLARES_METHOD → serializable_types.customizations.sequence.OrderedDict.fromkeys (Runtime class dictionary)
- serializable_types.customizations.sequence.OrderedDict — DECLARES_METHOD → serializable_types.customizations.sequence.OrderedDict.items (Runtime class dictionary)
- serializable_types.customizations.sequence.OrderedDict — DECLARES_METHOD → serializable_types.customizations.sequence.OrderedDict.iteritems (Runtime class dictionary)
- serializable_types.customizations.sequence.OrderedDict — DECLARES_METHOD → serializable_types.customizations.sequence.OrderedDict.iterkeys (Runtime class dictionary)
- serializable_types.customizations.sequence.OrderedDict — DECLARES_METHOD → serializable_types.customizations.sequence.OrderedDict.itervalues (Runtime class dictionary)
- serializable_types.customizations.sequence.OrderedDict — DECLARES_METHOD → serializable_types.customizations.sequence.OrderedDict.keys (Runtime class dictionary)
- serializable_types.customizations.sequence.OrderedDict — DECLARES_METHOD → serializable_types.customizations.sequence.OrderedDict.move_to_end (Runtime class dictionary)
- serializable_types.customizations.sequence.OrderedDict — DECLARES_METHOD → serializable_types.customizations.sequence.OrderedDict.pop (Runtime class dictionary)
- serializable_types.customizations.sequence.OrderedDict — DECLARES_METHOD → serializable_types.customizations.sequence.OrderedDict.popitem (Runtime class dictionary)
- serializable_types.customizations.sequence.OrderedDict — DECLARES_METHOD → serializable_types.customizations.sequence.OrderedDict.setdefault (Runtime class dictionary)
- serializable_types.customizations.sequence.OrderedDict — DECLARES_METHOD → serializable_types.customizations.sequence.OrderedDict.update (Runtime class dictionary)
- serializable_types.customizations.sequence.OrderedDict — DECLARES_METHOD → serializable_types.customizations.sequence.OrderedDict.values (Runtime class dictionary)
- serializable_types.customizations.sequence.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- serializable_types.customizations.sequence.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- serializable_types.customizations.sequence.ReflectionMetaclass — INHERITS → __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.sequence.SequenceComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.sequence.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.sequence.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- serializable_types.customizations.sequence.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.sequence.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- serializable_types.customizations.sequence.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.sequence.SerializableComponent.copy (Runtime class dictionary)
- serializable_types.customizations.sequence.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.sequence.SerializableComponent.isFilled (Runtime class dictionary)
- serializable_types.customizations.sequence.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.sequence.SerializableComponent.to_dict (Runtime class dictionary)
- serializable_types.customizations.sequence.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.sequence.SerializableComponent.weak_eq (Runtime class dictionary)
- serializable_types.customizations.sequence.SerializableComponent — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:50Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 26 relationships.
