# serializable_types.customizations.projection_decal runtime API

- Module: serializable_types.customizations.projection_decal
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:50Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### serializable_types.customizations.projection_decal

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "ApplyArea", 
    "C11nSerializationTypes", 
    "DEFAULT_DECAL_TINT_COLOR", 
    "DEFAULT_POSITION", 
    "DEFAULT_ROTATION", 
    "DEFAULT_SCALE", 
    "DEFAULT_SCALE_FACTOR_ID", 
    "FieldFlags", 
    "IS_EDITOR", 
    "Options", 
    "OrderedDict", 
    "ProjectionDecalComponent", 
    "ProjectionDecalMatchingTags", 
    "ReflectionMetaclass", 
    "SerializableComponent", 
    "absolute_import", 
    "intArrayField", 
    "intField", 
    "optionsEnumField", 
    "with_metaclass", 
    "xmlOnlyApplyAreaEnumField", 
    "xmlOnlyFloatArrayField", 
    "xmlOnlyIntField", 
    "xmlOnlyTagsField"
  ]
}

### serializable_types.customizations.projection_decal.ApplyArea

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

### serializable_types.customizations.projection_decal.ApplyArea.getAppliedCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.projection_decal.ApplyArea"
}

### serializable_types.customizations.projection_decal.C11nSerializationTypes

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

### serializable_types.customizations.projection_decal.DEFAULT_SCALE_FACTOR_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### serializable_types.customizations.projection_decal.FieldFlags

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

### serializable_types.customizations.projection_decal.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### serializable_types.customizations.projection_decal.Options

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "COMBO_MIRRORED", 
    "MIRRORED_HORIZONTALLY", 
    "MIRRORED_VERTICALLY", 
    "NONE", 
    "PROJECTION_DECALS_ALLOWED_OPTIONS", 
    "PROJECTION_DECALS_ALLOWED_OPTIONS_VALUE", 
    "RANGE"
  ], 
  "bases": []
}

### serializable_types.customizations.projection_decal.OrderedDict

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

### serializable_types.customizations.projection_decal.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.projection_decal.OrderedDict"
}

### serializable_types.customizations.projection_decal.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.projection_decal.OrderedDict"
}

### serializable_types.customizations.projection_decal.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.projection_decal.OrderedDict"
}

### serializable_types.customizations.projection_decal.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.projection_decal.OrderedDict"
}

### serializable_types.customizations.projection_decal.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.projection_decal.OrderedDict"
}

### serializable_types.customizations.projection_decal.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.projection_decal.OrderedDict"
}

### serializable_types.customizations.projection_decal.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.projection_decal.OrderedDict"
}

### serializable_types.customizations.projection_decal.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.projection_decal.OrderedDict"
}

### serializable_types.customizations.projection_decal.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.projection_decal.OrderedDict"
}

### serializable_types.customizations.projection_decal.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.projection_decal.OrderedDict"
}

### serializable_types.customizations.projection_decal.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.projection_decal.OrderedDict"
}

### serializable_types.customizations.projection_decal.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.projection_decal.OrderedDict"
}

### serializable_types.customizations.projection_decal.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.projection_decal.OrderedDict"
}

### serializable_types.customizations.projection_decal.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.projection_decal.OrderedDict"
}

### serializable_types.customizations.projection_decal.ProjectionDecalComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "customType", 
    "doubleSided", 
    "fields", 
    "id", 
    "isFilled", 
    "isMirroredHorizontally", 
    "isMirroredVertically", 
    "matchingTag", 
    "options", 
    "position", 
    "preview", 
    "progressionLevel", 
    "rotation", 
    "scale", 
    "scaleFactorId", 
    "showOn", 
    "slotId", 
    "tags", 
    "tintColor"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

### serializable_types.customizations.projection_decal.ProjectionDecalComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.projection_decal.ProjectionDecalComponent"
}

### serializable_types.customizations.projection_decal.ProjectionDecalComponent.isMirroredHorizontally

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.projection_decal.ProjectionDecalComponent"
}

### serializable_types.customizations.projection_decal.ProjectionDecalComponent.isMirroredVertically

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.projection_decal.ProjectionDecalComponent"
}

### serializable_types.customizations.projection_decal.ProjectionDecalComponent.matchingTag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serializable_types.customizations.projection_decal.ProjectionDecalComponent"
}

### serializable_types.customizations.projection_decal.ProjectionDecalMatchingTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "COVER", 
    "MIMIC", 
    "SAFE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### serializable_types.customizations.projection_decal.ReflectionMetaclass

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

### serializable_types.customizations.projection_decal.SerializableComponent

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

### serializable_types.customizations.projection_decal.SerializableComponent._SerializableComponent__eq

- Kind: method
- Signature: (self, other, ignoreFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.projection_decal.SerializableComponent"
}

### serializable_types.customizations.projection_decal.SerializableComponent._SerializableComponent__writeStr

- Kind: method
- Signature: (self, stream)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.projection_decal.SerializableComponent"
}

### serializable_types.customizations.projection_decal.SerializableComponent.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.projection_decal.SerializableComponent"
}

### serializable_types.customizations.projection_decal.SerializableComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.projection_decal.SerializableComponent"
}

### serializable_types.customizations.projection_decal.SerializableComponent.to_dict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.projection_decal.SerializableComponent"
}

### serializable_types.customizations.projection_decal.SerializableComponent.weak_eq

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.projection_decal.SerializableComponent"
}

### serializable_types.customizations.projection_decal.intArrayField

- Kind: function
- Signature: (default=, flags=FieldFlags.NONE)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serializable_types.customizations.projection_decal.intField

- Kind: function
- Signature: (default=0, nonXml=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serializable_types.customizations.projection_decal.optionsEnumField

- Kind: function
- Signature: (default=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serializable_types.customizations.projection_decal.with_metaclass

- Kind: function
- Signature: (meta, *bases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serializable_types.customizations.projection_decal.xmlOnlyApplyAreaEnumField

- Kind: function
- Signature: (default=0, flags=FieldFlags.NONE)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serializable_types.customizations.projection_decal.xmlOnlyFloatArrayField

- Kind: function
- Signature: (default=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serializable_types.customizations.projection_decal.xmlOnlyIntField

- Kind: function
- Signature: (default=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serializable_types.customizations.projection_decal.xmlOnlyTagsField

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

- serializable_types.customizations.projection_decal.ApplyArea — DECLARES_METHOD → serializable_types.customizations.projection_decal.ApplyArea.getAppliedCount (Runtime class dictionary)
- serializable_types.customizations.projection_decal.ApplyArea — INHERITS → __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.projection_decal.C11nSerializationTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.projection_decal.FieldFlags — INHERITS → enum.IntEnum (Runtime class __bases__)
- serializable_types.customizations.projection_decal.OrderedDict — DECLARES_METHOD → serializable_types.customizations.projection_decal.OrderedDict.clear (Runtime class dictionary)
- serializable_types.customizations.projection_decal.OrderedDict — DECLARES_METHOD → serializable_types.customizations.projection_decal.OrderedDict.copy (Runtime class dictionary)
- serializable_types.customizations.projection_decal.OrderedDict — DECLARES_METHOD → serializable_types.customizations.projection_decal.OrderedDict.fromkeys (Runtime class dictionary)
- serializable_types.customizations.projection_decal.OrderedDict — DECLARES_METHOD → serializable_types.customizations.projection_decal.OrderedDict.items (Runtime class dictionary)
- serializable_types.customizations.projection_decal.OrderedDict — DECLARES_METHOD → serializable_types.customizations.projection_decal.OrderedDict.iteritems (Runtime class dictionary)
- serializable_types.customizations.projection_decal.OrderedDict — DECLARES_METHOD → serializable_types.customizations.projection_decal.OrderedDict.iterkeys (Runtime class dictionary)
- serializable_types.customizations.projection_decal.OrderedDict — DECLARES_METHOD → serializable_types.customizations.projection_decal.OrderedDict.itervalues (Runtime class dictionary)
- serializable_types.customizations.projection_decal.OrderedDict — DECLARES_METHOD → serializable_types.customizations.projection_decal.OrderedDict.keys (Runtime class dictionary)
- serializable_types.customizations.projection_decal.OrderedDict — DECLARES_METHOD → serializable_types.customizations.projection_decal.OrderedDict.move_to_end (Runtime class dictionary)
- serializable_types.customizations.projection_decal.OrderedDict — DECLARES_METHOD → serializable_types.customizations.projection_decal.OrderedDict.pop (Runtime class dictionary)
- serializable_types.customizations.projection_decal.OrderedDict — DECLARES_METHOD → serializable_types.customizations.projection_decal.OrderedDict.popitem (Runtime class dictionary)
- serializable_types.customizations.projection_decal.OrderedDict — DECLARES_METHOD → serializable_types.customizations.projection_decal.OrderedDict.setdefault (Runtime class dictionary)
- serializable_types.customizations.projection_decal.OrderedDict — DECLARES_METHOD → serializable_types.customizations.projection_decal.OrderedDict.update (Runtime class dictionary)
- serializable_types.customizations.projection_decal.OrderedDict — DECLARES_METHOD → serializable_types.customizations.projection_decal.OrderedDict.values (Runtime class dictionary)
- serializable_types.customizations.projection_decal.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- serializable_types.customizations.projection_decal.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- serializable_types.customizations.projection_decal.ProjectionDecalComponent — DECLARES_METHOD → serializable_types.customizations.projection_decal.ProjectionDecalComponent.isFilled (Runtime class dictionary)
- serializable_types.customizations.projection_decal.ProjectionDecalComponent — DECLARES_METHOD → serializable_types.customizations.projection_decal.ProjectionDecalComponent.isMirroredHorizontally (Runtime class dictionary)
- serializable_types.customizations.projection_decal.ProjectionDecalComponent — DECLARES_METHOD → serializable_types.customizations.projection_decal.ProjectionDecalComponent.isMirroredVertically (Runtime class dictionary)
- serializable_types.customizations.projection_decal.ProjectionDecalComponent — DECLARES_PROPERTY → serializable_types.customizations.projection_decal.ProjectionDecalComponent.matchingTag (Runtime property descriptor)
- serializable_types.customizations.projection_decal.ProjectionDecalComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.projection_decal.ProjectionDecalMatchingTags — INHERITS → __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.projection_decal.ReflectionMetaclass — INHERITS → __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.projection_decal.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.projection_decal.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- serializable_types.customizations.projection_decal.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.projection_decal.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- serializable_types.customizations.projection_decal.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.projection_decal.SerializableComponent.copy (Runtime class dictionary)
- serializable_types.customizations.projection_decal.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.projection_decal.SerializableComponent.isFilled (Runtime class dictionary)
- serializable_types.customizations.projection_decal.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.projection_decal.SerializableComponent.to_dict (Runtime class dictionary)
- serializable_types.customizations.projection_decal.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.projection_decal.SerializableComponent.weak_eq (Runtime class dictionary)
- serializable_types.customizations.projection_decal.SerializableComponent — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:50Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 34 relationships.
