# serializable_types.customizations.camouflage runtime API

- Module: serializable_types.customizations.camouflage
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:49Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### serializable_types.customizations.camouflage

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ApplyArea", 
    "C11nSerializationTypes", 
    "CamouflageComponent", 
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

### serializable_types.customizations.camouflage.ApplyArea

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

### serializable_types.customizations.camouflage.ApplyArea.getAppliedCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.camouflage.ApplyArea"
}

### serializable_types.customizations.camouflage.C11nSerializationTypes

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

### serializable_types.customizations.camouflage.CamouflageComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "appliedTo", 
    "customType", 
    "fields", 
    "id", 
    "palette", 
    "patternSize", 
    "toDict"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

### serializable_types.customizations.camouflage.CamouflageComponent.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.camouflage.CamouflageComponent"
}

### serializable_types.customizations.camouflage.Dict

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

### serializable_types.customizations.camouflage.OrderedDict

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

### serializable_types.customizations.camouflage.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.camouflage.OrderedDict"
}

### serializable_types.customizations.camouflage.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.camouflage.OrderedDict"
}

### serializable_types.customizations.camouflage.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.camouflage.OrderedDict"
}

### serializable_types.customizations.camouflage.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.camouflage.OrderedDict"
}

### serializable_types.customizations.camouflage.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.camouflage.OrderedDict"
}

### serializable_types.customizations.camouflage.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.camouflage.OrderedDict"
}

### serializable_types.customizations.camouflage.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.camouflage.OrderedDict"
}

### serializable_types.customizations.camouflage.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.camouflage.OrderedDict"
}

### serializable_types.customizations.camouflage.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.camouflage.OrderedDict"
}

### serializable_types.customizations.camouflage.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.camouflage.OrderedDict"
}

### serializable_types.customizations.camouflage.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.camouflage.OrderedDict"
}

### serializable_types.customizations.camouflage.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.camouflage.OrderedDict"
}

### serializable_types.customizations.camouflage.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.camouflage.OrderedDict"
}

### serializable_types.customizations.camouflage.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.camouflage.OrderedDict"
}

### serializable_types.customizations.camouflage.ReflectionMetaclass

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

### serializable_types.customizations.camouflage.SerializableComponent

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

### serializable_types.customizations.camouflage.SerializableComponent._SerializableComponent__eq

- Kind: method
- Signature: (self, other, ignoreFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.camouflage.SerializableComponent"
}

### serializable_types.customizations.camouflage.SerializableComponent._SerializableComponent__writeStr

- Kind: method
- Signature: (self, stream)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.camouflage.SerializableComponent"
}

### serializable_types.customizations.camouflage.SerializableComponent.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.camouflage.SerializableComponent"
}

### serializable_types.customizations.camouflage.SerializableComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.camouflage.SerializableComponent"
}

### serializable_types.customizations.camouflage.SerializableComponent.to_dict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.camouflage.SerializableComponent"
}

### serializable_types.customizations.camouflage.SerializableComponent.weak_eq

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.camouflage.SerializableComponent"
}

### serializable_types.customizations.camouflage.applyAreaEnumField

- Kind: function
- Signature: (default=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serializable_types.customizations.camouflage.intField

- Kind: function
- Signature: (default=0, nonXml=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serializable_types.customizations.camouflage.with_metaclass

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

- serializable_types.customizations.camouflage.ApplyArea — DECLARES_METHOD → serializable_types.customizations.camouflage.ApplyArea.getAppliedCount (Runtime class dictionary)
- serializable_types.customizations.camouflage.ApplyArea — INHERITS → __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.camouflage.C11nSerializationTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.camouflage.CamouflageComponent — DECLARES_METHOD → serializable_types.customizations.camouflage.CamouflageComponent.toDict (Runtime class dictionary)
- serializable_types.customizations.camouflage.CamouflageComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.camouflage.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- serializable_types.customizations.camouflage.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- serializable_types.customizations.camouflage.OrderedDict — DECLARES_METHOD → serializable_types.customizations.camouflage.OrderedDict.clear (Runtime class dictionary)
- serializable_types.customizations.camouflage.OrderedDict — DECLARES_METHOD → serializable_types.customizations.camouflage.OrderedDict.copy (Runtime class dictionary)
- serializable_types.customizations.camouflage.OrderedDict — DECLARES_METHOD → serializable_types.customizations.camouflage.OrderedDict.fromkeys (Runtime class dictionary)
- serializable_types.customizations.camouflage.OrderedDict — DECLARES_METHOD → serializable_types.customizations.camouflage.OrderedDict.items (Runtime class dictionary)
- serializable_types.customizations.camouflage.OrderedDict — DECLARES_METHOD → serializable_types.customizations.camouflage.OrderedDict.iteritems (Runtime class dictionary)
- serializable_types.customizations.camouflage.OrderedDict — DECLARES_METHOD → serializable_types.customizations.camouflage.OrderedDict.iterkeys (Runtime class dictionary)
- serializable_types.customizations.camouflage.OrderedDict — DECLARES_METHOD → serializable_types.customizations.camouflage.OrderedDict.itervalues (Runtime class dictionary)
- serializable_types.customizations.camouflage.OrderedDict — DECLARES_METHOD → serializable_types.customizations.camouflage.OrderedDict.keys (Runtime class dictionary)
- serializable_types.customizations.camouflage.OrderedDict — DECLARES_METHOD → serializable_types.customizations.camouflage.OrderedDict.move_to_end (Runtime class dictionary)
- serializable_types.customizations.camouflage.OrderedDict — DECLARES_METHOD → serializable_types.customizations.camouflage.OrderedDict.pop (Runtime class dictionary)
- serializable_types.customizations.camouflage.OrderedDict — DECLARES_METHOD → serializable_types.customizations.camouflage.OrderedDict.popitem (Runtime class dictionary)
- serializable_types.customizations.camouflage.OrderedDict — DECLARES_METHOD → serializable_types.customizations.camouflage.OrderedDict.setdefault (Runtime class dictionary)
- serializable_types.customizations.camouflage.OrderedDict — DECLARES_METHOD → serializable_types.customizations.camouflage.OrderedDict.update (Runtime class dictionary)
- serializable_types.customizations.camouflage.OrderedDict — DECLARES_METHOD → serializable_types.customizations.camouflage.OrderedDict.values (Runtime class dictionary)
- serializable_types.customizations.camouflage.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- serializable_types.customizations.camouflage.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- serializable_types.customizations.camouflage.ReflectionMetaclass — INHERITS → __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.camouflage.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.camouflage.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- serializable_types.customizations.camouflage.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.camouflage.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- serializable_types.customizations.camouflage.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.camouflage.SerializableComponent.copy (Runtime class dictionary)
- serializable_types.customizations.camouflage.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.camouflage.SerializableComponent.isFilled (Runtime class dictionary)
- serializable_types.customizations.camouflage.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.camouflage.SerializableComponent.to_dict (Runtime class dictionary)
- serializable_types.customizations.camouflage.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.camouflage.SerializableComponent.weak_eq (Runtime class dictionary)
- serializable_types.customizations.camouflage.SerializableComponent — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:49Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 31 relationships.
