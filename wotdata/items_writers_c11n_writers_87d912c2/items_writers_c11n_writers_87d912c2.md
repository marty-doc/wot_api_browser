# items.writers.c11n_writers runtime API

- Module: items.writers.c11n_writers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:48Z
- Symbols: 154
- Resources: 0

## Runtime symbols

### items.writers.c11n_writers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 103, 
  "attribute_names": [
    "ALTERNATE_TO_NAME", 
    "ApplyArea", 
    "AttachmentXmlWriter", 
    "BaseCustomizationItemXmlWriter", 
    "BoolFilterConvertor", 
    "CUSTOMIZATION_ITEMS_NAME_TO_TYPE", 
    "CUSTOMIZATION_ITEMS_TYPE_TO_NAME", 
    "CamouflageTilingType", 
    "CamouflageXmlWriter", 
    "ComponentXmlSerializer", 
    "CustomizationType", 
    "CustomizationTypeNames", 
    "DECAL_TYPE_STRING", 
    "DEFAULT_GLOSS", 
    "DEFAULT_METALLIC", 
    "DEFAULT_POSITION", 
    "DEFAULT_ROTATION", 
    "DEFAULT_SCALE", 
    "DEFAULT_SCALE_FACTOR_ID", 
    "DecalType", 
    "DecalXmlWriter", 
    "Description", 
    "EMPTY_ITEM_ID", 
    "FILTER_ID_NAME", 
    "FieldFlags", 
    "FieldType", 
    "FieldTypes", 
    "FontXmlWriter", 
    "GroupSectionPicker", 
    "IS_EDITOR", 
    "ITEMS_FILTER_VALUE_DESCRIPTION", 
    "InsigniaXmlWriter", 
    "IntegerFilterConvertor", 
    "ItemsFilterDecalTypeConvertor", 
    "Math", 
    "ModificationXmlWriter", 
    "NAMES", 
    "PaintXmlWriter", 
    "PersonalNumberXmlWriter", 
    "ProjectionDecalType", 
    "ProjectionDecalXmlWriter", 
    "RENT_DEFAULT_BATTLES", 
    "ResMgr", 
    "SeasonType", 
    "SequenceXmlWriter", 
    "SerializableComponent", 
    "SerializationException", 
    "SoftException", 
    "StatTrackerXmlWriter", 
    "StringFilterConvertor", 
    "StyleItem", 
    "StyleXmlWriter", 
    "VEHICLE_FILTER_VALUE_DESCRIPTION", 
    "VehicleFilterLevelConvertor", 
    "VehicleFilterNationConvertor", 
    "VehicleFilterTagsConvertor", 
    "VehicleFilterVehicleConvertor", 
    "_C11nSerializationTypes", 
    "_natkey", 
    "_needWrite", 
    "_rewriteFn", 
    "_xml", 
    "absolute_import", 
    "correctTankNameByCurrentSectionName", 
    "encodeEnum", 
    "encodeFlagEnum", 
    "equalComparator", 
    "findOrCreate", 
    "getDefaultGlossTexture", 
    "isPropertyShared", 
    "iteritems", 
    "itervalues", 
    "iv", 
    "lmap", 
    "namedtuple", 
    "natsorted", 
    "parseIntCompactDescr", 
    "re", 
    "resizeSection", 
    "rewriteBool", 
    "rewriteCamouflageGlossMetallicSettings", 
    "rewriteCamouflageNormalSettings", 
    "rewriteCamouflageRotation", 
    "rewriteCamouflageScales", 
    "rewriteCamouflageTiling", 
    "rewriteCamouflageTilingSettings", 
    "rewriteEffects", 
    "rewriteEmissionParams", 
    "rewriteFloat", 
    "rewriteInt", 
    "rewritePalettes", 
    "rewriteString", 
    "rewriteTags", 
    "rewriteVector2", 
    "rewriteVector3", 
    "rewriteVector4", 
    "saveCustomizationItems", 
    "saveItemFilter", 
    "typing", 
    "writeFontAlphabet", 
    "writeFontType", 
    "writeGroup", 
    "writeItemType"
  ]
}

### items.writers.c11n_writers.ApplyArea

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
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

### items.writers.c11n_writers.ApplyArea.getAppliedCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.ApplyArea", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "appliedTo", 
      "appliedRange"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "65535"
    ], 
    "filename": "scripts/common/items/components/c11n_constants.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.AttachmentXmlWriter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "write"
  ], 
  "bases": [
    "items.writers.c11n_writers.BaseCustomizationItemXmlWriter"
  ]
}

### items.writers.c11n_writers.AttachmentXmlWriter.write

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.AttachmentXmlWriter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "section", 
      "group"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 1045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.BaseCustomizationItemXmlWriter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "writeBase", 
    "writeBaseGroup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.writers.c11n_writers.BaseCustomizationItemXmlWriter.writeBase

- Kind: method
- Signature: (self, item, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.BaseCustomizationItemXmlWriter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.BaseCustomizationItemXmlWriter.writeBaseGroup

- Kind: method
- Signature: (self, item, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.BaseCustomizationItemXmlWriter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.BoolFilterConvertor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "convertToString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.writers.c11n_writers.BoolFilterConvertor.convertToString

- Kind: method
- Signature: (self, valuesList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.BoolFilterConvertor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "valuesList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.CamouflageTilingType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ABSOLUTE", 
    "LEGACY", 
    "NONE", 
    "RANGE", 
    "RELATIVE", 
    "RELATIVEWITHFACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.writers.c11n_writers.CamouflageXmlWriter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "write"
  ], 
  "bases": [
    "items.writers.c11n_writers.BaseCustomizationItemXmlWriter"
  ]
}

### items.writers.c11n_writers.CamouflageXmlWriter.write

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.CamouflageXmlWriter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "section", 
      "group"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.ComponentXmlSerializer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ComponentXmlSerializer__encodeArray", 
    "_ComponentXmlSerializer__encodeCustomType", 
    "_ComponentXmlSerializer__encodeValue", 
    "encode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.writers.c11n_writers.ComponentXmlSerializer._ComponentXmlSerializer__encodeArray

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.ComponentXmlSerializer", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "section", 
      "key", 
      "value", 
      "fieldType", 
      "defaultValuesDict", 
      "deprecatedFieldsToWrite", 
      "valueType"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      "", 
      "0"
    ], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.ComponentXmlSerializer._ComponentXmlSerializer__encodeCustomType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.ComponentXmlSerializer", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "section", 
      "key", 
      "obj", 
      "defaultValuesDict", 
      "deprecatedFieldsToWrite", 
      "valueType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "0"
    ], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.ComponentXmlSerializer._ComponentXmlSerializer__encodeValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.ComponentXmlSerializer", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "section", 
      "key", 
      "value", 
      "fieldType", 
      "defaultValuesDict", 
      "deprecatedFieldsToWrite", 
      "valueType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "0"
    ], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.ComponentXmlSerializer.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.ComponentXmlSerializer", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "section", 
      "target", 
      "defaultValuesDict", 
      "deprecatedFieldsToWrite"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.CustomizationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "APPLIED_TO_TYPES", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "COMMON_TYPES", 
    "DECAL", 
    "DISMOUNT_TYPE", 
    "FONT", 
    "FULL_RANGE", 
    "INSIGNIA", 
    "ITEM_GROUP", 
    "MODIFICATION", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RANGE", 
    "SEQUENCE", 
    "SIMPLE_OUTFIT_COMPONENT_TYPES", 
    "SIMPLE_TYPES", 
    "STAT_TRACKER", 
    "STYLE", 
    "STYLE_ONLY_RANGE", 
    "TYPES_FOR_EDITABLE_STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.writers.c11n_writers.DEFAULT_GLOSS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.writers.c11n_writers.DEFAULT_METALLIC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.writers.c11n_writers.DEFAULT_SCALE_FACTOR_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.writers.c11n_writers.DecalType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "EMBLEM", 
    "INSCRIPTION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.writers.c11n_writers.DecalXmlWriter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "write"
  ], 
  "bases": [
    "items.writers.c11n_writers.BaseCustomizationItemXmlWriter"
  ]
}

### items.writers.c11n_writers.DecalXmlWriter.write

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.DecalXmlWriter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "section", 
      "group"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.Description

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

FiltedFiels(section, attributeName, convertor, defaultValue)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "attributeName", 
    "convertor", 
    "defaultValue", 
    "section"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.writers.c11n_writers.Description._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.Description", 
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

### items.writers.c11n_writers.Description._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new FiltedFiels object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.Description", 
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

### items.writers.c11n_writers.Description._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new FiltedFiels object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.Description", 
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

### items.writers.c11n_writers.Description.attributeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.Description"
}

### items.writers.c11n_writers.Description.convertor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.Description"
}

### items.writers.c11n_writers.Description.defaultValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.Description"
}

### items.writers.c11n_writers.Description.section

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.Description"
}

### items.writers.c11n_writers.EMPTY_ITEM_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.writers.c11n_writers.FieldFlags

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

### items.writers.c11n_writers.FieldType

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

### items.writers.c11n_writers.FieldType._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.FieldType", 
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

### items.writers.c11n_writers.FieldType._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new FieldType object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.FieldType", 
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

### items.writers.c11n_writers.FieldType._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new FieldType object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.FieldType", 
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

### items.writers.c11n_writers.FieldType.default

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.FieldType"
}

### items.writers.c11n_writers.FieldType.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.FieldType"
}

### items.writers.c11n_writers.FieldType.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.FieldType"
}

### items.writers.c11n_writers.FieldTypes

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

### items.writers.c11n_writers.FontXmlWriter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.writers.c11n_writers.FontXmlWriter.write

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.FontXmlWriter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "section", 
      "group"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 1131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.GroupSectionPicker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.writers.c11n_writers.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.writers.c11n_writers.InsigniaXmlWriter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "write"
  ], 
  "bases": [
    "items.writers.c11n_writers.BaseCustomizationItemXmlWriter"
  ]
}

### items.writers.c11n_writers.InsigniaXmlWriter.write

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.InsigniaXmlWriter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "section", 
      "group"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 1032, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.IntegerFilterConvertor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "convertToString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.writers.c11n_writers.IntegerFilterConvertor.convertToString

- Kind: method
- Signature: (self, valuesList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.IntegerFilterConvertor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "valuesList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.ItemsFilterDecalTypeConvertor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "convertToString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.writers.c11n_writers.ItemsFilterDecalTypeConvertor.convertToString

- Kind: method
- Signature: (self, valuesList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.ItemsFilterDecalTypeConvertor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "valuesList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.ModificationXmlWriter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "write"
  ], 
  "bases": [
    "items.writers.c11n_writers.BaseCustomizationItemXmlWriter"
  ]
}

### items.writers.c11n_writers.ModificationXmlWriter.write

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.ModificationXmlWriter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "section", 
      "group"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.PaintXmlWriter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "write"
  ], 
  "bases": [
    "items.writers.c11n_writers.BaseCustomizationItemXmlWriter"
  ]
}

### items.writers.c11n_writers.PaintXmlWriter.write

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.PaintXmlWriter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "section", 
      "group"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.PersonalNumberXmlWriter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "write"
  ], 
  "bases": [
    "items.writers.c11n_writers.BaseCustomizationItemXmlWriter"
  ]
}

### items.writers.c11n_writers.PersonalNumberXmlWriter.write

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.PersonalNumberXmlWriter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "section", 
      "group"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 1019, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.ProjectionDecalType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "POSITION", 
    "TAGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.writers.c11n_writers.ProjectionDecalXmlWriter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "write"
  ], 
  "bases": [
    "items.writers.c11n_writers.BaseCustomizationItemXmlWriter"
  ]
}

### items.writers.c11n_writers.ProjectionDecalXmlWriter.write

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.ProjectionDecalXmlWriter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "section", 
      "group"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.RENT_DEFAULT_BATTLES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.writers.c11n_writers.SeasonType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "COMMON_SEASONS", 
    "DESERT", 
    "EVENT", 
    "RANGE", 
    "REGULAR", 
    "SEASONS", 
    "SUMMER", 
    "UNDEFINED", 
    "WINTER", 
    "fromArenaKind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.writers.c11n_writers.SeasonType.fromArenaKind

- Kind: method
- Signature: (arenaKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.SeasonType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaKind"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_constants.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.SequenceXmlWriter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "write"
  ], 
  "bases": [
    "items.writers.c11n_writers.BaseCustomizationItemXmlWriter"
  ]
}

### items.writers.c11n_writers.SequenceXmlWriter.write

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.SequenceXmlWriter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "section", 
      "group"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.SerializableComponent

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

### items.writers.c11n_writers.SerializableComponent._SerializableComponent__eq

- Kind: method
- Signature: (self, other, ignoreFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.SerializableComponent", 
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

### items.writers.c11n_writers.SerializableComponent._SerializableComponent__writeStr

- Kind: method
- Signature: (self, stream)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.SerializableComponent", 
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

### items.writers.c11n_writers.SerializableComponent.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.SerializableComponent", 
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

### items.writers.c11n_writers.SerializableComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.SerializableComponent", 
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

### items.writers.c11n_writers.SerializableComponent.to_dict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.SerializableComponent", 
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

### items.writers.c11n_writers.SerializableComponent.weak_eq

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.SerializableComponent", 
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

### items.writers.c11n_writers.SerializationException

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

### items.writers.c11n_writers.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### items.writers.c11n_writers.StatTrackerXmlWriter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "write"
  ], 
  "bases": [
    "items.writers.c11n_writers.BaseCustomizationItemXmlWriter"
  ]
}

### items.writers.c11n_writers.StatTrackerXmlWriter.write

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.StatTrackerXmlWriter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "section", 
      "group"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.StringFilterConvertor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "convertToString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.writers.c11n_writers.StringFilterConvertor.convertToString

- Kind: method
- Signature: (self, valuesList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.StringFilterConvertor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "valuesList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.StyleItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_changeableSlotTypes", 
    "_iteratePartsOutfit", 
    "_opPartsOutfit", 
    "addPartsToOutfit", 
    "allSlots", 
    "alternateItems", 
    "changePartsOutfitExceptGunInsignia", 
    "changeableSlotTypes", 
    "clearableSlotTypes", 
    "dependencies", 
    "dependenciesAncestors", 
    "hasContaineOutfitPart", 
    "hasDependent", 
    "is3D", 
    "isEditable", 
    "isItemInstallable", 
    "isLockedOnVehicle", 
    "isProgression", 
    "isProgressionRewindEnabled", 
    "isRent", 
    "isVictim", 
    "isWithSerialNumber", 
    "itemType", 
    "itemsFilters", 
    "modelsSet", 
    "nonTankMaterials", 
    "outfits", 
    "questsProgression", 
    "removePartrsFromOutfit", 
    "rentCount", 
    "styleProgressions"
  ], 
  "bases": [
    "items.components.c11n_components.BaseCustomizationItem"
  ]
}

### items.writers.c11n_writers.StyleItem._iteratePartsOutfit

- Kind: method
- Signature: (self, season, intCDs, removeFromOutfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.StyleItem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "season", 
      "intCDs", 
      "removeFromOutfit"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.StyleItem._opPartsOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.StyleItem", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "func", 
      "season", 
      "outfitComponent", 
      "vehicleCD", 
      "intCDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.StyleItem.addPartsToOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.StyleItem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "season", 
      "outfitComponent", 
      "vehicleCD", 
      "intCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.StyleItem.changePartsOutfitExceptGunInsignia

- Kind: method
- Signature: (self, season, outfitComponent, *intCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.StyleItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "season", 
      "outfitComponent"
    ], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 638, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.writers.c11n_writers.StyleItem.changeableSlotTypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.StyleItem"
}

### items.writers.c11n_writers.StyleItem.clearableSlotTypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.StyleItem"
}

### items.writers.c11n_writers.StyleItem.hasContaineOutfitPart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.StyleItem"
}

### items.writers.c11n_writers.StyleItem.hasDependent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.StyleItem"
}

### items.writers.c11n_writers.StyleItem.is3D

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.StyleItem"
}

### items.writers.c11n_writers.StyleItem.isItemInstallable

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.StyleItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.StyleItem.isLockedOnVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.StyleItem"
}

### items.writers.c11n_writers.StyleItem.isProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.StyleItem"
}

### items.writers.c11n_writers.StyleItem.isProgressionRewindEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.StyleItem"
}

### items.writers.c11n_writers.StyleItem.isVictim

- Kind: method
- Signature: (self, color)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.StyleItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "color"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.StyleItem.isWithSerialNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.StyleItem"
}

### items.writers.c11n_writers.StyleItem.removePartrsFromOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.StyleItem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "season", 
      "outfitComponent", 
      "vehicleCD", 
      "intCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.StyleXmlWriter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_StyleXmlWriter__outfitSerializer", 
    "_StyleXmlWriter__write3dProgression", 
    "_StyleXmlWriter__writeAlternateItems", 
    "_StyleXmlWriter__writeDependencies", 
    "_StyleXmlWriter__writeFiltersItems", 
    "_StyleXmlWriter__writeOutfit", 
    "_StyleXmlWriter__writeOutfits", 
    "write"
  ], 
  "bases": [
    "items.writers.c11n_writers.BaseCustomizationItemXmlWriter"
  ]
}

### items.writers.c11n_writers.StyleXmlWriter._StyleXmlWriter__write3dProgression

- Kind: method
- Signature: (self, progression, isection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.StyleXmlWriter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "progression", 
      "isection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.StyleXmlWriter._StyleXmlWriter__writeAlternateItems

- Kind: method
- Signature: (self, alterItems, isection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.StyleXmlWriter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alterItems", 
      "isection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.StyleXmlWriter._StyleXmlWriter__writeDependencies

- Kind: method
- Signature: (self, dependencies, isection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.StyleXmlWriter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dependencies", 
      "isection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 921, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.StyleXmlWriter._StyleXmlWriter__writeFiltersItems

- Kind: method
- Signature: (self, filters, isection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.StyleXmlWriter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filters", 
      "isection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.StyleXmlWriter._StyleXmlWriter__writeOutfit

- Kind: method
- Signature: (self, oSections, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.StyleXmlWriter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "oSections", 
      "season", 
      "outfit"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.StyleXmlWriter._StyleXmlWriter__writeOutfits

- Kind: method
- Signature: (self, outfits, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.StyleXmlWriter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "outfits", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.StyleXmlWriter.write

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.StyleXmlWriter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "section", 
      "group"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.VehicleFilterLevelConvertor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "convertToString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.writers.c11n_writers.VehicleFilterLevelConvertor.convertToString

- Kind: method
- Signature: (self, valuesList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.VehicleFilterLevelConvertor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "valuesList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.VehicleFilterNationConvertor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "convertToString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.writers.c11n_writers.VehicleFilterNationConvertor.convertToString

- Kind: method
- Signature: (self, valuesList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.VehicleFilterNationConvertor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "valuesList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.VehicleFilterTagsConvertor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "convertToString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.writers.c11n_writers.VehicleFilterTagsConvertor.convertToString

- Kind: method
- Signature: (self, valuesList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.VehicleFilterTagsConvertor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "valuesList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.VehicleFilterVehicleConvertor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "convertToString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.writers.c11n_writers.VehicleFilterVehicleConvertor.convertToString

- Kind: method
- Signature: (self, valuesList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.writers.c11n_writers.VehicleFilterVehicleConvertor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "valuesList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers._C11nSerializationTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### items.writers.c11n_writers._natkey

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "s"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers._needWrite

- Kind: function
- Signature: (item, propertyPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "item", 
      "propertyPath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 1142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers._rewriteFn

- Kind: function
- Signature: (tp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tp"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 1146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.correctTankNameByCurrentSectionName

- Kind: function
- Signature: (section, tankName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "section", 
      "tankName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 1283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.encodeEnum

- Kind: function
- Signature: (enumClass, intValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "enumClass", 
      "intValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 1421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.encodeFlagEnum

- Kind: function
- Signature: (enumClass, intValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "enumClass", 
      "intValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 1410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.equalComparator

- Kind: function
- Signature: (tp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/type_traits.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.findOrCreate

- Kind: function
- Signature: (section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "section", 
      "subsectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.getDefaultGlossTexture

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.isPropertyShared

- Kind: function
- Signature: (instance, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "instance", 
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### items.writers.c11n_writers.itervalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### items.writers.c11n_writers.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "map(function, sequence[, sequence, ...]) -> list\n\nReturn a list of the results of applying the function to the items of\nthe argument sequence(s).  If more than one sequence is given, the\nfunction is called with an argument list consisting of the corresponding\nitem of each sequence, substituting None for missing values when not all\nsequences have the same length.  If the function is None, return a list of\nthe items of the sequence (or a list of tuples if more than one sequence).", 
    "kind": "native_callable"
  }
}

### items.writers.c11n_writers.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### items.writers.c11n_writers.natsorted

- Kind: function
- Signature: (seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seq"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.parseIntCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.resizeSection

- Kind: function
- Signature: (section, newSize, newName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "section", 
      "newSize", 
      "newName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.rewriteBool

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "section", 
      "subsectionName", 
      "item", 
      "propertyPath", 
      "defaultValue"
    ], 
    "code_flags": 16403, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 1157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.rewriteCamouflageGlossMetallicSettings

- Kind: function
- Signature: (section, camouflageItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "section", 
      "camouflageItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 1361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.rewriteCamouflageNormalSettings

- Kind: function
- Signature: (section, camouflageItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "section", 
      "camouflageItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 1380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.rewriteCamouflageRotation

- Kind: function
- Signature: (section, camouflageItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "section", 
      "camouflageItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 1251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.rewriteCamouflageScales

- Kind: function
- Signature: (section, camouflageItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "section", 
      "camouflageItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 1276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.rewriteCamouflageTiling

- Kind: function
- Signature: (section, camouflageItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "section", 
      "camouflageItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 1299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.rewriteCamouflageTilingSettings

- Kind: function
- Signature: (section, camouflageItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "section", 
      "camouflageItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 1330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.rewriteEffects

- Kind: function
- Signature: (item, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "item", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.rewriteEmissionParams

- Kind: function
- Signature: (section, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "section", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 1394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.rewriteFloat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "section", 
      "subsectionName", 
      "item", 
      "propertyPath", 
      "defaultValue"
    ], 
    "code_flags": 16403, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 1157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.rewriteInt

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "section", 
      "subsectionName", 
      "item", 
      "propertyPath", 
      "defaultValue"
    ], 
    "code_flags": 16403, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 1157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.rewritePalettes

- Kind: function
- Signature: (section, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "section", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 1216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.rewriteString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "section", 
      "subsectionName", 
      "item", 
      "propertyPath", 
      "defaultValue"
    ], 
    "code_flags": 16403, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 1157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.rewriteTags

- Kind: function
- Signature: (section, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "section", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 1190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.rewriteVector2

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "section", 
      "subsectionName", 
      "item", 
      "propertyPath", 
      "defaultValue"
    ], 
    "code_flags": 16403, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 1157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.rewriteVector3

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "section", 
      "subsectionName", 
      "item", 
      "propertyPath", 
      "defaultValue"
    ], 
    "code_flags": 16403, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 1157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.rewriteVector4

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "section", 
      "subsectionName", 
      "item", 
      "propertyPath", 
      "defaultValue"
    ], 
    "code_flags": 16403, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 1157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.saveCustomizationItems

- Kind: function
- Signature: (cache, folder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cache", 
      "folder"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.saveItemFilter

- Kind: function
- Signature: (filter, section, filterName, valueDescription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "filter", 
      "section", 
      "filterName", 
      "valueDescription"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.writeFontAlphabet

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 1098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.writeFontType

- Kind: function
- Signature: (writer, cache, folder, itemName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "writer", 
      "cache", 
      "folder", 
      "itemName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.writeGroup

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "itemWriter", 
      "group", 
      "groupSection", 
      "itemName", 
      "endGroupWriter"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.c11n_writers.writeItemType

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "writer", 
      "cache", 
      "folder", 
      "itemName", 
      "endGroupWriter"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 109, 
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

- items.writers.c11n_writers.ApplyArea — DECLARES_METHOD → items.writers.c11n_writers.ApplyArea.getAppliedCount (Runtime class dictionary)
- items.writers.c11n_writers.ApplyArea — INHERITS → __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.AttachmentXmlWriter — DECLARES_METHOD → items.writers.c11n_writers.AttachmentXmlWriter.write (Runtime class dictionary)
- items.writers.c11n_writers.AttachmentXmlWriter — INHERITS → items.writers.c11n_writers.BaseCustomizationItemXmlWriter (Runtime class __bases__)
- items.writers.c11n_writers.BaseCustomizationItemXmlWriter — DECLARES_METHOD → items.writers.c11n_writers.BaseCustomizationItemXmlWriter.writeBase (Runtime class dictionary)
- items.writers.c11n_writers.BaseCustomizationItemXmlWriter — DECLARES_METHOD → items.writers.c11n_writers.BaseCustomizationItemXmlWriter.writeBaseGroup (Runtime class dictionary)
- items.writers.c11n_writers.BaseCustomizationItemXmlWriter — INHERITS → __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.BoolFilterConvertor — DECLARES_METHOD → items.writers.c11n_writers.BoolFilterConvertor.convertToString (Runtime class dictionary)
- items.writers.c11n_writers.BoolFilterConvertor — INHERITS → __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.CamouflageTilingType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.CamouflageXmlWriter — DECLARES_METHOD → items.writers.c11n_writers.CamouflageXmlWriter.write (Runtime class dictionary)
- items.writers.c11n_writers.CamouflageXmlWriter — INHERITS → items.writers.c11n_writers.BaseCustomizationItemXmlWriter (Runtime class __bases__)
- items.writers.c11n_writers.ComponentXmlSerializer — DECLARES_METHOD → items.writers.c11n_writers.ComponentXmlSerializer._ComponentXmlSerializer__encodeArray (Runtime class dictionary)
- items.writers.c11n_writers.ComponentXmlSerializer — DECLARES_METHOD → items.writers.c11n_writers.ComponentXmlSerializer._ComponentXmlSerializer__encodeCustomType (Runtime class dictionary)
- items.writers.c11n_writers.ComponentXmlSerializer — DECLARES_METHOD → items.writers.c11n_writers.ComponentXmlSerializer._ComponentXmlSerializer__encodeValue (Runtime class dictionary)
- items.writers.c11n_writers.ComponentXmlSerializer — DECLARES_METHOD → items.writers.c11n_writers.ComponentXmlSerializer.encode (Runtime class dictionary)
- items.writers.c11n_writers.ComponentXmlSerializer — INHERITS → __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.CustomizationType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.DecalType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.DecalXmlWriter — DECLARES_METHOD → items.writers.c11n_writers.DecalXmlWriter.write (Runtime class dictionary)
- items.writers.c11n_writers.DecalXmlWriter — INHERITS → items.writers.c11n_writers.BaseCustomizationItemXmlWriter (Runtime class __bases__)
- items.writers.c11n_writers.Description — DECLARES_METHOD → items.writers.c11n_writers.Description._asdict (Runtime class dictionary)
- items.writers.c11n_writers.Description — DECLARES_METHOD → items.writers.c11n_writers.Description._make (Runtime class dictionary)
- items.writers.c11n_writers.Description — DECLARES_METHOD → items.writers.c11n_writers.Description._replace (Runtime class dictionary)
- items.writers.c11n_writers.Description — DECLARES_PROPERTY → items.writers.c11n_writers.Description.attributeName (Runtime property descriptor)
- items.writers.c11n_writers.Description — DECLARES_PROPERTY → items.writers.c11n_writers.Description.convertor (Runtime property descriptor)
- items.writers.c11n_writers.Description — DECLARES_PROPERTY → items.writers.c11n_writers.Description.defaultValue (Runtime property descriptor)
- items.writers.c11n_writers.Description — DECLARES_PROPERTY → items.writers.c11n_writers.Description.section (Runtime property descriptor)
- items.writers.c11n_writers.Description — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.writers.c11n_writers.FieldFlags — INHERITS → enum.IntEnum (Runtime class __bases__)
- items.writers.c11n_writers.FieldTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.FieldType — DECLARES_METHOD → items.writers.c11n_writers.FieldType._asdict (Runtime class dictionary)
- items.writers.c11n_writers.FieldType — DECLARES_METHOD → items.writers.c11n_writers.FieldType._make (Runtime class dictionary)
- items.writers.c11n_writers.FieldType — DECLARES_METHOD → items.writers.c11n_writers.FieldType._replace (Runtime class dictionary)
- items.writers.c11n_writers.FieldType — DECLARES_PROPERTY → items.writers.c11n_writers.FieldType.default (Runtime property descriptor)
- items.writers.c11n_writers.FieldType — DECLARES_PROPERTY → items.writers.c11n_writers.FieldType.flags (Runtime property descriptor)
- items.writers.c11n_writers.FieldType — DECLARES_PROPERTY → items.writers.c11n_writers.FieldType.type (Runtime property descriptor)
- items.writers.c11n_writers.FieldType — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.writers.c11n_writers.FontXmlWriter — DECLARES_METHOD → items.writers.c11n_writers.FontXmlWriter.write (Runtime class dictionary)
- items.writers.c11n_writers.FontXmlWriter — INHERITS → __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.GroupSectionPicker — INHERITS → __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.InsigniaXmlWriter — DECLARES_METHOD → items.writers.c11n_writers.InsigniaXmlWriter.write (Runtime class dictionary)
- items.writers.c11n_writers.InsigniaXmlWriter — INHERITS → items.writers.c11n_writers.BaseCustomizationItemXmlWriter (Runtime class __bases__)
- items.writers.c11n_writers.IntegerFilterConvertor — DECLARES_METHOD → items.writers.c11n_writers.IntegerFilterConvertor.convertToString (Runtime class dictionary)
- items.writers.c11n_writers.IntegerFilterConvertor — INHERITS → __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.ItemsFilterDecalTypeConvertor — DECLARES_METHOD → items.writers.c11n_writers.ItemsFilterDecalTypeConvertor.convertToString (Runtime class dictionary)
- items.writers.c11n_writers.ItemsFilterDecalTypeConvertor — INHERITS → __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.ModificationXmlWriter — DECLARES_METHOD → items.writers.c11n_writers.ModificationXmlWriter.write (Runtime class dictionary)
- items.writers.c11n_writers.ModificationXmlWriter — INHERITS → items.writers.c11n_writers.BaseCustomizationItemXmlWriter (Runtime class __bases__)
- items.writers.c11n_writers.PaintXmlWriter — DECLARES_METHOD → items.writers.c11n_writers.PaintXmlWriter.write (Runtime class dictionary)
- items.writers.c11n_writers.PaintXmlWriter — INHERITS → items.writers.c11n_writers.BaseCustomizationItemXmlWriter (Runtime class __bases__)
- items.writers.c11n_writers.PersonalNumberXmlWriter — DECLARES_METHOD → items.writers.c11n_writers.PersonalNumberXmlWriter.write (Runtime class dictionary)
- items.writers.c11n_writers.PersonalNumberXmlWriter — INHERITS → items.writers.c11n_writers.BaseCustomizationItemXmlWriter (Runtime class __bases__)
- items.writers.c11n_writers.ProjectionDecalType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.ProjectionDecalXmlWriter — DECLARES_METHOD → items.writers.c11n_writers.ProjectionDecalXmlWriter.write (Runtime class dictionary)
- items.writers.c11n_writers.ProjectionDecalXmlWriter — INHERITS → items.writers.c11n_writers.BaseCustomizationItemXmlWriter (Runtime class __bases__)
- items.writers.c11n_writers.SeasonType — DECLARES_METHOD → items.writers.c11n_writers.SeasonType.fromArenaKind (Runtime class dictionary)
- items.writers.c11n_writers.SeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.SequenceXmlWriter — DECLARES_METHOD → items.writers.c11n_writers.SequenceXmlWriter.write (Runtime class dictionary)
- items.writers.c11n_writers.SequenceXmlWriter — INHERITS → items.writers.c11n_writers.BaseCustomizationItemXmlWriter (Runtime class __bases__)
- items.writers.c11n_writers.SerializableComponent — DECLARES_METHOD → items.writers.c11n_writers.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- items.writers.c11n_writers.SerializableComponent — DECLARES_METHOD → items.writers.c11n_writers.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- items.writers.c11n_writers.SerializableComponent — DECLARES_METHOD → items.writers.c11n_writers.SerializableComponent.copy (Runtime class dictionary)
- items.writers.c11n_writers.SerializableComponent — DECLARES_METHOD → items.writers.c11n_writers.SerializableComponent.isFilled (Runtime class dictionary)
- items.writers.c11n_writers.SerializableComponent — DECLARES_METHOD → items.writers.c11n_writers.SerializableComponent.to_dict (Runtime class dictionary)
- items.writers.c11n_writers.SerializableComponent — DECLARES_METHOD → items.writers.c11n_writers.SerializableComponent.weak_eq (Runtime class dictionary)
- items.writers.c11n_writers.SerializableComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.SerializationException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- items.writers.c11n_writers.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- items.writers.c11n_writers.StatTrackerXmlWriter — DECLARES_METHOD → items.writers.c11n_writers.StatTrackerXmlWriter.write (Runtime class dictionary)
- items.writers.c11n_writers.StatTrackerXmlWriter — INHERITS → items.writers.c11n_writers.BaseCustomizationItemXmlWriter (Runtime class __bases__)
- items.writers.c11n_writers.StringFilterConvertor — DECLARES_METHOD → items.writers.c11n_writers.StringFilterConvertor.convertToString (Runtime class dictionary)
- items.writers.c11n_writers.StringFilterConvertor — INHERITS → __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.StyleItem — DECLARES_METHOD → items.writers.c11n_writers.StyleItem._iteratePartsOutfit (Runtime class dictionary)
- items.writers.c11n_writers.StyleItem — DECLARES_METHOD → items.writers.c11n_writers.StyleItem._opPartsOutfit (Runtime class dictionary)
- items.writers.c11n_writers.StyleItem — DECLARES_METHOD → items.writers.c11n_writers.StyleItem.addPartsToOutfit (Runtime class dictionary)
- items.writers.c11n_writers.StyleItem — DECLARES_METHOD → items.writers.c11n_writers.StyleItem.changePartsOutfitExceptGunInsignia (Runtime class dictionary)
- items.writers.c11n_writers.StyleItem — DECLARES_METHOD → items.writers.c11n_writers.StyleItem.isItemInstallable (Runtime class dictionary)
- items.writers.c11n_writers.StyleItem — DECLARES_METHOD → items.writers.c11n_writers.StyleItem.isVictim (Runtime class dictionary)
- items.writers.c11n_writers.StyleItem — DECLARES_METHOD → items.writers.c11n_writers.StyleItem.removePartrsFromOutfit (Runtime class dictionary)
- items.writers.c11n_writers.StyleItem — DECLARES_PROPERTY → items.writers.c11n_writers.StyleItem.changeableSlotTypes (Runtime property descriptor)
- items.writers.c11n_writers.StyleItem — DECLARES_PROPERTY → items.writers.c11n_writers.StyleItem.clearableSlotTypes (Runtime property descriptor)
- items.writers.c11n_writers.StyleItem — DECLARES_PROPERTY → items.writers.c11n_writers.StyleItem.hasContaineOutfitPart (Runtime property descriptor)
- items.writers.c11n_writers.StyleItem — DECLARES_PROPERTY → items.writers.c11n_writers.StyleItem.hasDependent (Runtime property descriptor)
- items.writers.c11n_writers.StyleItem — DECLARES_PROPERTY → items.writers.c11n_writers.StyleItem.is3D (Runtime property descriptor)
- items.writers.c11n_writers.StyleItem — DECLARES_PROPERTY → items.writers.c11n_writers.StyleItem.isLockedOnVehicle (Runtime property descriptor)
- items.writers.c11n_writers.StyleItem — DECLARES_PROPERTY → items.writers.c11n_writers.StyleItem.isProgression (Runtime property descriptor)
- items.writers.c11n_writers.StyleItem — DECLARES_PROPERTY → items.writers.c11n_writers.StyleItem.isProgressionRewindEnabled (Runtime property descriptor)
- items.writers.c11n_writers.StyleItem — DECLARES_PROPERTY → items.writers.c11n_writers.StyleItem.isWithSerialNumber (Runtime property descriptor)
- items.writers.c11n_writers.StyleItem — INHERITS → items.components.c11n_components.BaseCustomizationItem (Runtime class __bases__)
- items.writers.c11n_writers.StyleXmlWriter — DECLARES_METHOD → items.writers.c11n_writers.StyleXmlWriter._StyleXmlWriter__write3dProgression (Runtime class dictionary)
- items.writers.c11n_writers.StyleXmlWriter — DECLARES_METHOD → items.writers.c11n_writers.StyleXmlWriter._StyleXmlWriter__writeAlternateItems (Runtime class dictionary)
- items.writers.c11n_writers.StyleXmlWriter — DECLARES_METHOD → items.writers.c11n_writers.StyleXmlWriter._StyleXmlWriter__writeDependencies (Runtime class dictionary)
- items.writers.c11n_writers.StyleXmlWriter — DECLARES_METHOD → items.writers.c11n_writers.StyleXmlWriter._StyleXmlWriter__writeFiltersItems (Runtime class dictionary)
- items.writers.c11n_writers.StyleXmlWriter — DECLARES_METHOD → items.writers.c11n_writers.StyleXmlWriter._StyleXmlWriter__writeOutfit (Runtime class dictionary)
- items.writers.c11n_writers.StyleXmlWriter — DECLARES_METHOD → items.writers.c11n_writers.StyleXmlWriter._StyleXmlWriter__writeOutfits (Runtime class dictionary)
- items.writers.c11n_writers.StyleXmlWriter — DECLARES_METHOD → items.writers.c11n_writers.StyleXmlWriter.write (Runtime class dictionary)
- items.writers.c11n_writers.StyleXmlWriter — INHERITS → items.writers.c11n_writers.BaseCustomizationItemXmlWriter (Runtime class __bases__)
- items.writers.c11n_writers.VehicleFilterLevelConvertor — DECLARES_METHOD → items.writers.c11n_writers.VehicleFilterLevelConvertor.convertToString (Runtime class dictionary)
- items.writers.c11n_writers.VehicleFilterLevelConvertor — INHERITS → __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.VehicleFilterNationConvertor — DECLARES_METHOD → items.writers.c11n_writers.VehicleFilterNationConvertor.convertToString (Runtime class dictionary)
- items.writers.c11n_writers.VehicleFilterNationConvertor — INHERITS → __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.VehicleFilterTagsConvertor — DECLARES_METHOD → items.writers.c11n_writers.VehicleFilterTagsConvertor.convertToString (Runtime class dictionary)
- items.writers.c11n_writers.VehicleFilterTagsConvertor — INHERITS → __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.VehicleFilterVehicleConvertor — DECLARES_METHOD → items.writers.c11n_writers.VehicleFilterVehicleConvertor.convertToString (Runtime class dictionary)
- items.writers.c11n_writers.VehicleFilterVehicleConvertor — INHERITS → __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers._C11nSerializationTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers — IMPORTS → Math (Runtime module namespace reference)
- items.writers.c11n_writers — IMPORTS → ResMgr (Runtime module namespace reference)
- items.writers.c11n_writers — IMPORTS → items._xml (Runtime module namespace reference)
- items.writers.c11n_writers — IMPORTS → items.vehicles (Runtime module namespace reference)
- items.writers.c11n_writers — IMPORTS → re (Runtime module namespace reference)
- items.writers.c11n_writers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:48Z | runtime_introspection | Read-only REPL inventory: 154 symbols and 113 relationships.
