# serializable_types.customizations.decal runtime API

- Module: serializable_types.customizations.decal
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:50Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### serializable_types.customizations.decal

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ApplyArea", 
    "C11nSerializationTypes", 
    "DecalComponent", 
    "Dict", 
    "OrderedDict", 
    "ReflectionMetaclass", 
    "SerializableComponent", 
    "absolute_import", 
    "applyAreaEnumField", 
    "intField", 
    "with_metaclass"
  ]
}

### serializable_types.customizations.decal.ApplyArea

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 71, 
  "attribute_names": [
    "ALL", 
    "CAMOUFLAGE_REGIONS", 
    "CAMOUFLAGE_REGIONS_VALUE", 
    "CHASSIS", 
    "CHASSIS_1", 
    "CHASSIS_2", 
    "CHASSIS_3", 
    "CHASSIS_PAINT_REGIONS", 
    "CHASSIS_REGIONS", 
    "CHASSIS_REGIONS_VALUE", 
    "DECAL_REGIONS", 
    "DECAL_REGIONS_VALUE", 
    "EMBLEM_REGIONS", 
    "EMBLEM_REGIONS_VALUE", 
    "GUN", 
    "GUN_1", 
    "GUN_2", 
    "GUN_3", 
    "GUN_CAMOUFLAGE_REGIONS", 
    "GUN_DECAL_REGIONS", 
    "GUN_EMBLEM_REGIONS", 
    "GUN_INSCRIPTION_REGIONS", 
    "GUN_INSIGNIA_REGIONS", 
    "GUN_PAINT_REGIONS", 
    "GUN_PERSONAL_NUMBER_REGIONS", 
    "GUN_REGIONS", 
    "GUN_REGIONS_VALUE", 
    "HULL", 
    "HULL_1", 
    "HULL_2", 
    "HULL_3", 
    "HULL_CAMOUFLAGE_REGIONS", 
    "HULL_DECAL_REGIONS", 
    "HULL_EMBLEM_REGIONS", 
    "HULL_INSCRIPTION_REGIONS", 
    "HULL_INSIGNIA_REGIONS", 
    "HULL_PAINT_REGIONS", 
    "HULL_PERSONAL_NUMBER_REGIONS", 
    "HULL_REGIONS", 
    "HULL_REGIONS_VALUE", 
    "INSCRIPTION_REGIONS", 
    "INSCRIPTION_REGIONS_VALUE", 
    "INSIGNIA_REGIONS", 
    "INSIGNIA_REGIONS_VALUE", 
    "MODIFICATION_REGIONS", 
    "NONE", 
    "PAINT_REGIONS", 
    "PAINT_REGIONS_VALUE", 
    "PERSONAL_NUMBER_REGIONS", 
    "PERSONAL_NUMBER_REGIONS_VALUE", 
    "RANGE", 
    "RANGE_REGIONS_VALUE", 
    "TURRET", 
    "TURRET_1", 
    "TURRET_2", 
    "TURRET_3", 
    "TURRET_CAMOUFLAGE_REGIONS", 
    "TURRET_DECAL_REGIONS", 
    "TURRET_EMBLEM_REGIONS", 
    "TURRET_INSCRIPTION_REGIONS", 
    "TURRET_INSIGNIA_REGIONS", 
    "TURRET_PAINT_REGIONS", 
    "TURRET_PERSONAL_NUMBER_REGIONS", 
    "TURRET_REGIONS", 
    "TURRET_REGIONS_VALUE", 
    "USER_PAINT_ALLOWED_REGIONS", 
    "getAppliedCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### serializable_types.customizations.decal.ApplyArea.getAppliedCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.decal.ApplyArea"
}

### serializable_types.customizations.decal.C11nSerializationTypes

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

### serializable_types.customizations.decal.DecalComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "appliedTo", 
    "customType", 
    "fields", 
    "id", 
    "progressionLevel", 
    "toDict"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

### serializable_types.customizations.decal.DecalComponent.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.decal.DecalComponent"
}

### serializable_types.customizations.decal.Dict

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

### serializable_types.customizations.decal.OrderedDict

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

### serializable_types.customizations.decal.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.decal.OrderedDict"
}

### serializable_types.customizations.decal.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.decal.OrderedDict"
}

### serializable_types.customizations.decal.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.decal.OrderedDict"
}

### serializable_types.customizations.decal.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.decal.OrderedDict"
}

### serializable_types.customizations.decal.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.decal.OrderedDict"
}

### serializable_types.customizations.decal.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.decal.OrderedDict"
}

### serializable_types.customizations.decal.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.decal.OrderedDict"
}

### serializable_types.customizations.decal.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.decal.OrderedDict"
}

### serializable_types.customizations.decal.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.decal.OrderedDict"
}

### serializable_types.customizations.decal.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.decal.OrderedDict"
}

### serializable_types.customizations.decal.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.decal.OrderedDict"
}

### serializable_types.customizations.decal.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.decal.OrderedDict"
}

### serializable_types.customizations.decal.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.decal.OrderedDict"
}

### serializable_types.customizations.decal.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.decal.OrderedDict"
}

### serializable_types.customizations.decal.ReflectionMetaclass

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

### serializable_types.customizations.decal.SerializableComponent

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

### serializable_types.customizations.decal.SerializableComponent._SerializableComponent__eq

- Kind: method
- Signature: (self, other, ignoreFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.decal.SerializableComponent"
}

### serializable_types.customizations.decal.SerializableComponent._SerializableComponent__writeStr

- Kind: method
- Signature: (self, stream)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.decal.SerializableComponent"
}

### serializable_types.customizations.decal.SerializableComponent.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.decal.SerializableComponent"
}

### serializable_types.customizations.decal.SerializableComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.decal.SerializableComponent"
}

### serializable_types.customizations.decal.SerializableComponent.to_dict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.decal.SerializableComponent"
}

### serializable_types.customizations.decal.SerializableComponent.weak_eq

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.decal.SerializableComponent"
}

### serializable_types.customizations.decal.applyAreaEnumField

- Kind: function
- Signature: (default=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serializable_types.customizations.decal.intField

- Kind: function
- Signature: (default=0, nonXml=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serializable_types.customizations.decal.with_metaclass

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

- serializable_types.customizations.decal.ApplyArea — DECLARES_METHOD → serializable_types.customizations.decal.ApplyArea.getAppliedCount (Runtime class dictionary)
- serializable_types.customizations.decal.ApplyArea — INHERITS → __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.decal.C11nSerializationTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.decal.DecalComponent — DECLARES_METHOD → serializable_types.customizations.decal.DecalComponent.toDict (Runtime class dictionary)
- serializable_types.customizations.decal.DecalComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.decal.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- serializable_types.customizations.decal.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- serializable_types.customizations.decal.OrderedDict — DECLARES_METHOD → serializable_types.customizations.decal.OrderedDict.clear (Runtime class dictionary)
- serializable_types.customizations.decal.OrderedDict — DECLARES_METHOD → serializable_types.customizations.decal.OrderedDict.copy (Runtime class dictionary)
- serializable_types.customizations.decal.OrderedDict — DECLARES_METHOD → serializable_types.customizations.decal.OrderedDict.fromkeys (Runtime class dictionary)
- serializable_types.customizations.decal.OrderedDict — DECLARES_METHOD → serializable_types.customizations.decal.OrderedDict.items (Runtime class dictionary)
- serializable_types.customizations.decal.OrderedDict — DECLARES_METHOD → serializable_types.customizations.decal.OrderedDict.iteritems (Runtime class dictionary)
- serializable_types.customizations.decal.OrderedDict — DECLARES_METHOD → serializable_types.customizations.decal.OrderedDict.iterkeys (Runtime class dictionary)
- serializable_types.customizations.decal.OrderedDict — DECLARES_METHOD → serializable_types.customizations.decal.OrderedDict.itervalues (Runtime class dictionary)
- serializable_types.customizations.decal.OrderedDict — DECLARES_METHOD → serializable_types.customizations.decal.OrderedDict.keys (Runtime class dictionary)
- serializable_types.customizations.decal.OrderedDict — DECLARES_METHOD → serializable_types.customizations.decal.OrderedDict.move_to_end (Runtime class dictionary)
- serializable_types.customizations.decal.OrderedDict — DECLARES_METHOD → serializable_types.customizations.decal.OrderedDict.pop (Runtime class dictionary)
- serializable_types.customizations.decal.OrderedDict — DECLARES_METHOD → serializable_types.customizations.decal.OrderedDict.popitem (Runtime class dictionary)
- serializable_types.customizations.decal.OrderedDict — DECLARES_METHOD → serializable_types.customizations.decal.OrderedDict.setdefault (Runtime class dictionary)
- serializable_types.customizations.decal.OrderedDict — DECLARES_METHOD → serializable_types.customizations.decal.OrderedDict.update (Runtime class dictionary)
- serializable_types.customizations.decal.OrderedDict — DECLARES_METHOD → serializable_types.customizations.decal.OrderedDict.values (Runtime class dictionary)
- serializable_types.customizations.decal.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- serializable_types.customizations.decal.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- serializable_types.customizations.decal.ReflectionMetaclass — INHERITS → __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.decal.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.decal.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- serializable_types.customizations.decal.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.decal.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- serializable_types.customizations.decal.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.decal.SerializableComponent.copy (Runtime class dictionary)
- serializable_types.customizations.decal.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.decal.SerializableComponent.isFilled (Runtime class dictionary)
- serializable_types.customizations.decal.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.decal.SerializableComponent.to_dict (Runtime class dictionary)
- serializable_types.customizations.decal.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.decal.SerializableComponent.weak_eq (Runtime class dictionary)
- serializable_types.customizations.decal.SerializableComponent — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:50Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 31 relationships.
