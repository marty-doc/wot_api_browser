# serialization.component_xml_deserializer runtime API

- Module: serialization.component_xml_deserializer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:52Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### serialization.component_xml_deserializer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "Any", 
    "ApplyArea", 
    "ComponentXmlDeserializer", 
    "FieldFlags", 
    "FieldTypes", 
    "IS_EDITOR", 
    "Options", 
    "ResMgr", 
    "SerializableComponent", 
    "SerializationException", 
    "Tuple", 
    "absolute_import", 
    "decodeEnum", 
    "getEditorOnlySection", 
    "iteritems"
  ]
}

### serialization.component_xml_deserializer.ApplyArea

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

### serialization.component_xml_deserializer.ApplyArea.getAppliedCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.component_xml_deserializer.ApplyArea"
}

### serialization.component_xml_deserializer.ComponentXmlDeserializer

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

### serialization.component_xml_deserializer.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeArray

- Kind: method
- Signature: (self, itemType, ctx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.component_xml_deserializer.ComponentXmlDeserializer"
}

### serialization.component_xml_deserializer.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeCustomType

- Kind: method
- Signature: (self, customType, ctx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.component_xml_deserializer.ComponentXmlDeserializer"
}

### serialization.component_xml_deserializer.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeEnum

- Kind: method
- Signature: (self, value, enum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.component_xml_deserializer.ComponentXmlDeserializer"
}

### serialization.component_xml_deserializer.ComponentXmlDeserializer.decode

- Kind: method
- Signature: (self, itemType, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.component_xml_deserializer.ComponentXmlDeserializer"
}

### serialization.component_xml_deserializer.FieldFlags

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

### serialization.component_xml_deserializer.FieldTypes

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

### serialization.component_xml_deserializer.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### serialization.component_xml_deserializer.Options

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

### serialization.component_xml_deserializer.SerializableComponent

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

### serialization.component_xml_deserializer.SerializableComponent._SerializableComponent__eq

- Kind: method
- Signature: (self, other, ignoreFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.component_xml_deserializer.SerializableComponent"
}

### serialization.component_xml_deserializer.SerializableComponent._SerializableComponent__writeStr

- Kind: method
- Signature: (self, stream)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.component_xml_deserializer.SerializableComponent"
}

### serialization.component_xml_deserializer.SerializableComponent.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.component_xml_deserializer.SerializableComponent"
}

### serialization.component_xml_deserializer.SerializableComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.component_xml_deserializer.SerializableComponent"
}

### serialization.component_xml_deserializer.SerializableComponent.to_dict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.component_xml_deserializer.SerializableComponent"
}

### serialization.component_xml_deserializer.SerializableComponent.weak_eq

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.component_xml_deserializer.SerializableComponent"
}

### serialization.component_xml_deserializer.SerializationException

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

### serialization.component_xml_deserializer.Tuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### serialization.component_xml_deserializer.decodeEnum

- Kind: function
- Signature: (value, enum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serialization.component_xml_deserializer.getEditorOnlySection

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serialization.component_xml_deserializer.iteritems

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

- serialization.component_xml_deserializer.ApplyArea — DECLARES_METHOD → serialization.component_xml_deserializer.ApplyArea.getAppliedCount (Runtime class dictionary)
- serialization.component_xml_deserializer.ApplyArea — INHERITS → __builtin__.object (Runtime class __bases__)
- serialization.component_xml_deserializer.ComponentXmlDeserializer — DECLARES_METHOD → serialization.component_xml_deserializer.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeArray (Runtime class dictionary)
- serialization.component_xml_deserializer.ComponentXmlDeserializer — DECLARES_METHOD → serialization.component_xml_deserializer.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeCustomType (Runtime class dictionary)
- serialization.component_xml_deserializer.ComponentXmlDeserializer — DECLARES_METHOD → serialization.component_xml_deserializer.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeEnum (Runtime class dictionary)
- serialization.component_xml_deserializer.ComponentXmlDeserializer — DECLARES_METHOD → serialization.component_xml_deserializer.ComponentXmlDeserializer.decode (Runtime class dictionary)
- serialization.component_xml_deserializer.ComponentXmlDeserializer — INHERITS → __builtin__.object (Runtime class __bases__)
- serialization.component_xml_deserializer.FieldFlags — INHERITS → enum.IntEnum (Runtime class __bases__)
- serialization.component_xml_deserializer.FieldTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- serialization.component_xml_deserializer.SerializableComponent — DECLARES_METHOD → serialization.component_xml_deserializer.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- serialization.component_xml_deserializer.SerializableComponent — DECLARES_METHOD → serialization.component_xml_deserializer.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- serialization.component_xml_deserializer.SerializableComponent — DECLARES_METHOD → serialization.component_xml_deserializer.SerializableComponent.copy (Runtime class dictionary)
- serialization.component_xml_deserializer.SerializableComponent — DECLARES_METHOD → serialization.component_xml_deserializer.SerializableComponent.isFilled (Runtime class dictionary)
- serialization.component_xml_deserializer.SerializableComponent — DECLARES_METHOD → serialization.component_xml_deserializer.SerializableComponent.to_dict (Runtime class dictionary)
- serialization.component_xml_deserializer.SerializableComponent — DECLARES_METHOD → serialization.component_xml_deserializer.SerializableComponent.weak_eq (Runtime class dictionary)
- serialization.component_xml_deserializer.SerializableComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- serialization.component_xml_deserializer.SerializationException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- serialization.component_xml_deserializer.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- serialization.component_xml_deserializer — IMPORTS → ResMgr (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:52Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 19 relationships.
