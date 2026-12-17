# items.customizations runtime API

- Module: items.customizations
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:19Z
- Symbols: 135
- Resources: 0

## Runtime symbols

### items.customizations

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 82, 
  "attribute_names": [
    "ApplyArea", 
    "AttachmentComponent", 
    "CamouflageComponent", 
    "ComponentBinDeserializer", 
    "ComponentXmlDeserializer", 
    "CustomizationOutfit", 
    "CustomizationType", 
    "CustomizationTypeNames", 
    "DecalComponent", 
    "Dict", 
    "EMPTY_ITEM_ID", 
    "EmptyComponent", 
    "FieldFlags", 
    "FieldType", 
    "FieldTypes", 
    "IS_BASEAPP", 
    "IS_CELLAPP", 
    "InsigniaComponent", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "MAX_ATTACHMENTS", 
    "MAX_STAT_TRACKERS", 
    "MAX_USERS_PROJECTION_DECALS", 
    "NamedVector", 
    "Optional", 
    "OutfitLogEntry", 
    "PaintComponent", 
    "PersonalNumberComponent", 
    "ProjectionDecalComponent", 
    "SeasonType", 
    "SequenceComponent", 
    "SerializableComponent", 
    "SerializableComponentChildType", 
    "SerializationException", 
    "SoftException", 
    "StatTrackerComponent", 
    "TYPE_CHECKING", 
    "TypeVar", 
    "_CUSTOMIZATION_CLASSES", 
    "_clamp", 
    "_clamp16", 
    "_unclamp", 
    "_unclamp16", 
    "absolute_import", 
    "applyAreaEnumField", 
    "arrayField", 
    "base64compat", 
    "checkItemInCompDescr", 
    "cn", 
    "copy", 
    "createNationalEmblemComponents", 
    "customArrayField", 
    "customFieldType", 
    "decodeEnum", 
    "division", 
    "getAllItemsFromOutfit", 
    "getBattleOutfit", 
    "getEditorOnlySection", 
    "getHullCamouflageCd", 
    "getNationalEmblemsOutfit", 
    "getOutfitType", 
    "getVehicleOutfit", 
    "intArrayField", 
    "intField", 
    "isEditedStyle", 
    "makeCompDescr", 
    "makeLogOutfitValues", 
    "optionsEnumField", 
    "parseBattleOutfit", 
    "parseC11sComponentDescr", 
    "parseCompDescr", 
    "parseOutfitDescr", 
    "round_py2_style_int", 
    "strField", 
    "vehicles", 
    "viewitems", 
    "xmlOnlyApplyAreaEnumField", 
    "xmlOnlyFloatArrayField", 
    "xmlOnlyFloatField", 
    "xmlOnlyIntField", 
    "xmlOnlyTagsField", 
    "xrange"
  ]
}

### items.customizations.ApplyArea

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

### items.customizations.ApplyArea.getAppliedCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.ApplyArea", 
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

### items.customizations.AttachmentComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "customType", 
    "fields", 
    "id", 
    "isRotated", 
    "rotated", 
    "scaleFactorId", 
    "setScaleFactorId", 
    "slotId"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

### items.customizations.AttachmentComponent.isRotated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.customizations.AttachmentComponent"
}

### items.customizations.AttachmentComponent.setScaleFactorId

- Kind: method
- Signature: (self, itemScaleFactorId, slotScaleFactorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.AttachmentComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemScaleFactorId", 
      "slotScaleFactorId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/attachment.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.CamouflageComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### items.customizations.CamouflageComponent.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.CamouflageComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/camouflage.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.ComponentBinDeserializer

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

### items.customizations.ComponentBinDeserializer._ComponentBinDeserializer__decodeArray

- Kind: method
- Signature: (self, itemType, k, path, next, wanted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.ComponentBinDeserializer", 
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

### items.customizations.ComponentBinDeserializer._ComponentBinDeserializer__decodeCustomType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.ComponentBinDeserializer", 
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

### items.customizations.ComponentBinDeserializer._ComponentBinDeserializer__decodeString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.ComponentBinDeserializer", 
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

### items.customizations.ComponentBinDeserializer.decode

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.ComponentBinDeserializer", 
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

### items.customizations.ComponentBinDeserializer.hasItem

- Kind: method
- Signature: (self, data, path, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.ComponentBinDeserializer", 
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

### items.customizations.ComponentXmlDeserializer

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

### items.customizations.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeArray

- Kind: method
- Signature: (self, itemType, ctx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.ComponentXmlDeserializer", 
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

### items.customizations.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeCustomType

- Kind: method
- Signature: (self, customType, ctx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.ComponentXmlDeserializer", 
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

### items.customizations.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeEnum

- Kind: method
- Signature: (self, value, enum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.ComponentXmlDeserializer", 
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

### items.customizations.ComponentXmlDeserializer.decode

- Kind: method
- Signature: (self, itemType, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.ComponentXmlDeserializer", 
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

### items.customizations.CustomizationOutfit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "applyAreaBitmaskToDict", 
    "applyDiff", 
    "attachments", 
    "camouflages", 
    "countComponents", 
    "customType", 
    "decals", 
    "dismountComponents", 
    "dismountUnsuitableComponents", 
    "empty", 
    "fields", 
    "getDiff", 
    "getGunInsignias", 
    "getInvisibilityCamouflageId", 
    "insignias", 
    "makeCompDescr", 
    "modifications", 
    "paints", 
    "personal_numbers", 
    "projection_decals", 
    "removeComponent", 
    "removeComponents", 
    "sequences", 
    "serial_number", 
    "shrinkAreaBitmask", 
    "slotIdToDict", 
    "stat_trackers", 
    "styleId", 
    "styleProgressionLevel", 
    "wipe"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

### items.customizations.CustomizationOutfit.applyAreaBitmaskToDict

- Kind: method
- Signature: (components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.CustomizationOutfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "components"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.CustomizationOutfit.applyDiff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.CustomizationOutfit", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "outfit", 
      "ignoreStyleDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.CustomizationOutfit.countComponents

- Kind: method
- Signature: (self, componentId, typeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.CustomizationOutfit", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentId", 
      "typeId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.CustomizationOutfit.dismountComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.CustomizationOutfit", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "applyArea", 
      "dismountTypes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.CustomizationOutfit.dismountUnsuitableComponents

- Kind: method
- Signature: (self, vehDescr, oldVehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.CustomizationOutfit", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "oldVehDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.CustomizationOutfit.empty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.customizations.CustomizationOutfit"
}

### items.customizations.CustomizationOutfit.getDiff

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.CustomizationOutfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.CustomizationOutfit.getGunInsignias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.CustomizationOutfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.CustomizationOutfit.getInvisibilityCamouflageId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.CustomizationOutfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.CustomizationOutfit.makeCompDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.CustomizationOutfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.CustomizationOutfit.removeComponent

- Kind: method
- Signature: (self, componentId, typeId, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.CustomizationOutfit", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "componentId", 
      "typeId", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.CustomizationOutfit.removeComponents

- Kind: method
- Signature: (self, typeIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.CustomizationOutfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeIds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.CustomizationOutfit.shrinkAreaBitmask

- Kind: method
- Signature: (components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.CustomizationOutfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "components"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.CustomizationOutfit.slotIdToDict

- Kind: method
- Signature: (components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.CustomizationOutfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "components"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.CustomizationOutfit.wipe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.CustomizationOutfit", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "gameParams", 
      "cache", 
      "getGroupedComponentPrice", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.CustomizationType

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

### items.customizations.DecalComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### items.customizations.DecalComponent.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.DecalComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/decal.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### items.customizations.EMPTY_ITEM_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.customizations.EmptyComponent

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

### items.customizations.FieldFlags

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

### items.customizations.FieldType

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

### items.customizations.FieldType._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.FieldType", 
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

### items.customizations.FieldType._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new FieldType object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.customizations.FieldType", 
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

### items.customizations.FieldType._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new FieldType object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.customizations.FieldType", 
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

### items.customizations.FieldType.default

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.customizations.FieldType"
}

### items.customizations.FieldType.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.customizations.FieldType"
}

### items.customizations.FieldType.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.customizations.FieldType"
}

### items.customizations.FieldTypes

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

### items.customizations.IS_BASEAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.customizations.IS_CELLAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.customizations.InsigniaComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "appliedTo", 
    "customType", 
    "fields", 
    "id", 
    "isGunInsignia"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

### items.customizations.InsigniaComponent.isGunInsignia

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.InsigniaComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/insignia.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### items.customizations.MAX_ATTACHMENTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.customizations.MAX_STAT_TRACKERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.customizations.MAX_USERS_PROJECTION_DECALS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.customizations.NamedVector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "collections.defaultdict"
  ]
}

### items.customizations.OutfitLogEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_OutfitLogEntry__getAttachmentsData", 
    "_OutfitLogEntry__getCamouflageCd", 
    "_OutfitLogEntry__getDecalCd", 
    "_OutfitLogEntry__getItemCompDescr", 
    "_OutfitLogEntry__getItemCompDescrWithProgression", 
    "_OutfitLogEntry__getPaintCd", 
    "_OutfitLogEntry__getPersonalNumberCd", 
    "_OutfitLogEntry__getPersonalNumberData", 
    "_OutfitLogEntry__getProjectionDecalData", 
    "_OutfitLogEntry__getStatTrackersData", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.customizations.OutfitLogEntry._OutfitLogEntry__getAttachmentsData

- Kind: method
- Signature: (self, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.OutfitLogEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "number"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/customizations.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.OutfitLogEntry._OutfitLogEntry__getCamouflageCd

- Kind: method
- Signature: (self, area)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.OutfitLogEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "area"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/customizations.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.OutfitLogEntry._OutfitLogEntry__getDecalCd

- Kind: method
- Signature: (self, area)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.OutfitLogEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "area"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/customizations.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.OutfitLogEntry._OutfitLogEntry__getItemCompDescr

- Kind: method
- Signature: (storage, area, cdFormatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.OutfitLogEntry", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "storage", 
      "area", 
      "cdFormatter"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/customizations.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.OutfitLogEntry._OutfitLogEntry__getItemCompDescrWithProgression

- Kind: method
- Signature: (storage, area, cdFormatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.OutfitLogEntry", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "storage", 
      "area", 
      "cdFormatter"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/customizations.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.OutfitLogEntry._OutfitLogEntry__getPaintCd

- Kind: method
- Signature: (self, area)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.OutfitLogEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "area"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/customizations.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.OutfitLogEntry._OutfitLogEntry__getPersonalNumberCd

- Kind: method
- Signature: (self, area)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.OutfitLogEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "area"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/customizations.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.OutfitLogEntry._OutfitLogEntry__getPersonalNumberData

- Kind: method
- Signature: (self, area)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.OutfitLogEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "area"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/customizations.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.OutfitLogEntry._OutfitLogEntry__getProjectionDecalData

- Kind: method
- Signature: (self, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.OutfitLogEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "number"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/customizations.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.OutfitLogEntry._OutfitLogEntry__getStatTrackersData

- Kind: method
- Signature: (self, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.OutfitLogEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "number"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/customizations.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.OutfitLogEntry.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.OutfitLogEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/customizations.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.PaintComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "appliedTo", 
    "customType", 
    "fields", 
    "id", 
    "toDict"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

### items.customizations.PaintComponent.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.PaintComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/paint.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.PersonalNumberComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "appliedTo", 
    "customType", 
    "fields", 
    "id", 
    "isFilled", 
    "number", 
    "toDict"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

### items.customizations.PersonalNumberComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.PersonalNumberComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/personal_number.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.PersonalNumberComponent.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.PersonalNumberComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/personal_number.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.ProjectionDecalComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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

### items.customizations.ProjectionDecalComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.ProjectionDecalComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/projection_decal.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.ProjectionDecalComponent.isMirroredHorizontally

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.ProjectionDecalComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/projection_decal.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.ProjectionDecalComponent.isMirroredVertically

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.ProjectionDecalComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/projection_decal.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.ProjectionDecalComponent.matchingTag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.customizations.ProjectionDecalComponent"
}

### items.customizations.SeasonType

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

### items.customizations.SeasonType.fromArenaKind

- Kind: method
- Signature: (arenaKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.SeasonType", 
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

### items.customizations.SequenceComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### items.customizations.SerializableComponent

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

### items.customizations.SerializableComponent._SerializableComponent__eq

- Kind: method
- Signature: (self, other, ignoreFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.SerializableComponent", 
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

### items.customizations.SerializableComponent._SerializableComponent__writeStr

- Kind: method
- Signature: (self, stream)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.SerializableComponent", 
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

### items.customizations.SerializableComponent.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.SerializableComponent", 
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

### items.customizations.SerializableComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.SerializableComponent", 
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

### items.customizations.SerializableComponent.to_dict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.SerializableComponent", 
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

### items.customizations.SerializableComponent.weak_eq

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.SerializableComponent", 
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

### items.customizations.SerializationException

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

### items.customizations.SoftException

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

### items.customizations.StatTrackerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### items.customizations.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.customizations.TypeVar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_get_type_vars"
  ], 
  "bases": [
    "typing._TypingBase"
  ]
}

### items.customizations.TypeVar._get_type_vars

- Kind: method
- Signature: (self, tvars)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.TypeVar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tvars"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations._clamp

- Kind: function
- Signature: (value, minValue, maxValue, limit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "value", 
      "minValue", 
      "maxValue", 
      "limit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/customizations.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations._clamp16

- Kind: function
- Signature: (value, minValue, maxValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "value", 
      "minValue", 
      "maxValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/customizations.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations._unclamp

- Kind: function
- Signature: (value, minValue, maxValue, limit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "value", 
      "minValue", 
      "maxValue", 
      "limit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/customizations.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations._unclamp16

- Kind: function
- Signature: (value, minValue, maxValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "value", 
      "minValue", 
      "maxValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/customizations.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.applyAreaEnumField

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

### items.customizations.arrayField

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

### items.customizations.checkItemInCompDescr

- Kind: function
- Signature: (item, customizationElementCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "item", 
      "customizationElementCompDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/customizations.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.createNationalEmblemComponents

- Kind: function
- Signature: (vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/customizations.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.customArrayField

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

### items.customizations.customFieldType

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

### items.customizations.decodeEnum

- Kind: function
- Signature: (value, enum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "value", 
      "enum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.getAllItemsFromOutfit

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "cc", 
      "outfit", 
      "ignoreHiddenCamouflage", 
      "ignoreEmpty", 
      "ignoreStyleOnly", 
      "skipCommonElements"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True", 
      "True", 
      "False"
    ], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.getBattleOutfit

- Kind: function
- Signature: (getter, vehType, arenaKind, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "getter", 
      "vehType", 
      "arenaKind", 
      "bonusType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/customizations.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.getEditorOnlySection

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "section", 
      "createNewSection"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.getHullCamouflageCd

- Kind: function
- Signature: (outfitDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "outfitDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/customizations.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.getNationalEmblemsOutfit

- Kind: function
- Signature: (vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/customizations.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.getOutfitType

- Kind: function
- Signature: (arenaKind, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "arenaKind", 
      "bonusType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/customizations.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.getVehicleOutfit

- Kind: function
- Signature: (outfits, vehTypeDescr, outfitType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "outfits", 
      "vehTypeDescr", 
      "outfitType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/customizations.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.intArrayField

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

### items.customizations.intField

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

### items.customizations.isEditedStyle

- Kind: function
- Signature: (outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/customizations.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.makeCompDescr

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

### items.customizations.makeLogOutfitValues

- Kind: function
- Signature: (outfitDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "outfitDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/customizations.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.optionsEnumField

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

### items.customizations.parseBattleOutfit

- Kind: function
- Signature: (outfit, cache, arenaKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "outfit", 
      "cache", 
      "arenaKind"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/customizations.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.parseC11sComponentDescr

- Kind: function
- Signature: (customizationElementCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "customizationElementCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/__init__.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.parseCompDescr

- Kind: function
- Signature: (customizationElementCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "customizationElementCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/__init__.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.parseOutfitDescr

- Kind: function
- Signature: (outfitDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "outfitDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/customizations.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.round_py2_style_int

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.customizations.strField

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

### items.customizations.viewitems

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
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### items.customizations.xmlOnlyApplyAreaEnumField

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

### items.customizations.xmlOnlyFloatArrayField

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

### items.customizations.xmlOnlyFloatField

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

### items.customizations.xmlOnlyIntField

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

### items.customizations.xmlOnlyTagsField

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

### items.customizations.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 0, 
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

- items.customizations.ApplyArea — DECLARES_METHOD → items.customizations.ApplyArea.getAppliedCount (Runtime class dictionary)
- items.customizations.ApplyArea — INHERITS → __builtin__.object (Runtime class __bases__)
- items.customizations.AttachmentComponent — DECLARES_METHOD → items.customizations.AttachmentComponent.setScaleFactorId (Runtime class dictionary)
- items.customizations.AttachmentComponent — DECLARES_PROPERTY → items.customizations.AttachmentComponent.isRotated (Runtime property descriptor)
- items.customizations.AttachmentComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- items.customizations.CamouflageComponent — DECLARES_METHOD → items.customizations.CamouflageComponent.toDict (Runtime class dictionary)
- items.customizations.CamouflageComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- items.customizations.ComponentBinDeserializer — DECLARES_METHOD → items.customizations.ComponentBinDeserializer._ComponentBinDeserializer__decodeArray (Runtime class dictionary)
- items.customizations.ComponentBinDeserializer — DECLARES_METHOD → items.customizations.ComponentBinDeserializer._ComponentBinDeserializer__decodeCustomType (Runtime class dictionary)
- items.customizations.ComponentBinDeserializer — DECLARES_METHOD → items.customizations.ComponentBinDeserializer._ComponentBinDeserializer__decodeString (Runtime class dictionary)
- items.customizations.ComponentBinDeserializer — DECLARES_METHOD → items.customizations.ComponentBinDeserializer.decode (Runtime class dictionary)
- items.customizations.ComponentBinDeserializer — DECLARES_METHOD → items.customizations.ComponentBinDeserializer.hasItem (Runtime class dictionary)
- items.customizations.ComponentBinDeserializer — INHERITS → __builtin__.object (Runtime class __bases__)
- items.customizations.ComponentXmlDeserializer — DECLARES_METHOD → items.customizations.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeArray (Runtime class dictionary)
- items.customizations.ComponentXmlDeserializer — DECLARES_METHOD → items.customizations.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeCustomType (Runtime class dictionary)
- items.customizations.ComponentXmlDeserializer — DECLARES_METHOD → items.customizations.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeEnum (Runtime class dictionary)
- items.customizations.ComponentXmlDeserializer — DECLARES_METHOD → items.customizations.ComponentXmlDeserializer.decode (Runtime class dictionary)
- items.customizations.ComponentXmlDeserializer — INHERITS → __builtin__.object (Runtime class __bases__)
- items.customizations.CustomizationOutfit — DECLARES_METHOD → items.customizations.CustomizationOutfit.applyAreaBitmaskToDict (Runtime class dictionary)
- items.customizations.CustomizationOutfit — DECLARES_METHOD → items.customizations.CustomizationOutfit.applyDiff (Runtime class dictionary)
- items.customizations.CustomizationOutfit — DECLARES_METHOD → items.customizations.CustomizationOutfit.countComponents (Runtime class dictionary)
- items.customizations.CustomizationOutfit — DECLARES_METHOD → items.customizations.CustomizationOutfit.dismountComponents (Runtime class dictionary)
- items.customizations.CustomizationOutfit — DECLARES_METHOD → items.customizations.CustomizationOutfit.dismountUnsuitableComponents (Runtime class dictionary)
- items.customizations.CustomizationOutfit — DECLARES_METHOD → items.customizations.CustomizationOutfit.getDiff (Runtime class dictionary)
- items.customizations.CustomizationOutfit — DECLARES_METHOD → items.customizations.CustomizationOutfit.getGunInsignias (Runtime class dictionary)
- items.customizations.CustomizationOutfit — DECLARES_METHOD → items.customizations.CustomizationOutfit.getInvisibilityCamouflageId (Runtime class dictionary)
- items.customizations.CustomizationOutfit — DECLARES_METHOD → items.customizations.CustomizationOutfit.makeCompDescr (Runtime class dictionary)
- items.customizations.CustomizationOutfit — DECLARES_METHOD → items.customizations.CustomizationOutfit.removeComponent (Runtime class dictionary)
- items.customizations.CustomizationOutfit — DECLARES_METHOD → items.customizations.CustomizationOutfit.removeComponents (Runtime class dictionary)
- items.customizations.CustomizationOutfit — DECLARES_METHOD → items.customizations.CustomizationOutfit.shrinkAreaBitmask (Runtime class dictionary)
- items.customizations.CustomizationOutfit — DECLARES_METHOD → items.customizations.CustomizationOutfit.slotIdToDict (Runtime class dictionary)
- items.customizations.CustomizationOutfit — DECLARES_METHOD → items.customizations.CustomizationOutfit.wipe (Runtime class dictionary)
- items.customizations.CustomizationOutfit — DECLARES_PROPERTY → items.customizations.CustomizationOutfit.empty (Runtime property descriptor)
- items.customizations.CustomizationOutfit — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- items.customizations.CustomizationType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.customizations.DecalComponent — DECLARES_METHOD → items.customizations.DecalComponent.toDict (Runtime class dictionary)
- items.customizations.DecalComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- items.customizations.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- items.customizations.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- items.customizations.EmptyComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- items.customizations.FieldFlags — INHERITS → enum.IntEnum (Runtime class __bases__)
- items.customizations.FieldTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- items.customizations.FieldType — DECLARES_METHOD → items.customizations.FieldType._asdict (Runtime class dictionary)
- items.customizations.FieldType — DECLARES_METHOD → items.customizations.FieldType._make (Runtime class dictionary)
- items.customizations.FieldType — DECLARES_METHOD → items.customizations.FieldType._replace (Runtime class dictionary)
- items.customizations.FieldType — DECLARES_PROPERTY → items.customizations.FieldType.default (Runtime property descriptor)
- items.customizations.FieldType — DECLARES_PROPERTY → items.customizations.FieldType.flags (Runtime property descriptor)
- items.customizations.FieldType — DECLARES_PROPERTY → items.customizations.FieldType.type (Runtime property descriptor)
- items.customizations.FieldType — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.customizations.InsigniaComponent — DECLARES_METHOD → items.customizations.InsigniaComponent.isGunInsignia (Runtime class dictionary)
- items.customizations.InsigniaComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- items.customizations.NamedVector — INHERITS → collections.defaultdict (Runtime class __bases__)
- items.customizations.OutfitLogEntry — DECLARES_METHOD → items.customizations.OutfitLogEntry._OutfitLogEntry__getAttachmentsData (Runtime class dictionary)
- items.customizations.OutfitLogEntry — DECLARES_METHOD → items.customizations.OutfitLogEntry._OutfitLogEntry__getCamouflageCd (Runtime class dictionary)
- items.customizations.OutfitLogEntry — DECLARES_METHOD → items.customizations.OutfitLogEntry._OutfitLogEntry__getDecalCd (Runtime class dictionary)
- items.customizations.OutfitLogEntry — DECLARES_METHOD → items.customizations.OutfitLogEntry._OutfitLogEntry__getItemCompDescr (Runtime class dictionary)
- items.customizations.OutfitLogEntry — DECLARES_METHOD → items.customizations.OutfitLogEntry._OutfitLogEntry__getItemCompDescrWithProgression (Runtime class dictionary)
- items.customizations.OutfitLogEntry — DECLARES_METHOD → items.customizations.OutfitLogEntry._OutfitLogEntry__getPaintCd (Runtime class dictionary)
- items.customizations.OutfitLogEntry — DECLARES_METHOD → items.customizations.OutfitLogEntry._OutfitLogEntry__getPersonalNumberCd (Runtime class dictionary)
- items.customizations.OutfitLogEntry — DECLARES_METHOD → items.customizations.OutfitLogEntry._OutfitLogEntry__getPersonalNumberData (Runtime class dictionary)
- items.customizations.OutfitLogEntry — DECLARES_METHOD → items.customizations.OutfitLogEntry._OutfitLogEntry__getProjectionDecalData (Runtime class dictionary)
- items.customizations.OutfitLogEntry — DECLARES_METHOD → items.customizations.OutfitLogEntry._OutfitLogEntry__getStatTrackersData (Runtime class dictionary)
- items.customizations.OutfitLogEntry — DECLARES_METHOD → items.customizations.OutfitLogEntry.toDict (Runtime class dictionary)
- items.customizations.OutfitLogEntry — INHERITS → __builtin__.object (Runtime class __bases__)
- items.customizations.PaintComponent — DECLARES_METHOD → items.customizations.PaintComponent.toDict (Runtime class dictionary)
- items.customizations.PaintComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- items.customizations.PersonalNumberComponent — DECLARES_METHOD → items.customizations.PersonalNumberComponent.isFilled (Runtime class dictionary)
- items.customizations.PersonalNumberComponent — DECLARES_METHOD → items.customizations.PersonalNumberComponent.toDict (Runtime class dictionary)
- items.customizations.PersonalNumberComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- items.customizations.ProjectionDecalComponent — DECLARES_METHOD → items.customizations.ProjectionDecalComponent.isFilled (Runtime class dictionary)
- items.customizations.ProjectionDecalComponent — DECLARES_METHOD → items.customizations.ProjectionDecalComponent.isMirroredHorizontally (Runtime class dictionary)
- items.customizations.ProjectionDecalComponent — DECLARES_METHOD → items.customizations.ProjectionDecalComponent.isMirroredVertically (Runtime class dictionary)
- items.customizations.ProjectionDecalComponent — DECLARES_PROPERTY → items.customizations.ProjectionDecalComponent.matchingTag (Runtime property descriptor)
- items.customizations.ProjectionDecalComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- items.customizations.SeasonType — DECLARES_METHOD → items.customizations.SeasonType.fromArenaKind (Runtime class dictionary)
- items.customizations.SeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.customizations.SequenceComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- items.customizations.SerializableComponent — DECLARES_METHOD → items.customizations.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- items.customizations.SerializableComponent — DECLARES_METHOD → items.customizations.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- items.customizations.SerializableComponent — DECLARES_METHOD → items.customizations.SerializableComponent.copy (Runtime class dictionary)
- items.customizations.SerializableComponent — DECLARES_METHOD → items.customizations.SerializableComponent.isFilled (Runtime class dictionary)
- items.customizations.SerializableComponent — DECLARES_METHOD → items.customizations.SerializableComponent.to_dict (Runtime class dictionary)
- items.customizations.SerializableComponent — DECLARES_METHOD → items.customizations.SerializableComponent.weak_eq (Runtime class dictionary)
- items.customizations.SerializableComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- items.customizations.SerializationException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- items.customizations.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- items.customizations.StatTrackerComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- items.customizations.TypeVar — DECLARES_METHOD → items.customizations.TypeVar._get_type_vars (Runtime class dictionary)
- items.customizations.TypeVar — INHERITS → typing._TypingBase (Runtime class __bases__)
- items.customizations.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- items.customizations — IMPORTS → copy (Runtime module namespace reference)
- items.customizations — IMPORTS → items.components.c11n_components (Runtime module namespace reference)
- items.customizations — IMPORTS → items.vehicles (Runtime module namespace reference)
- items.customizations — IMPORTS → py2to3.compat.base64compat (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:19Z | runtime_introspection | Read-only REPL inventory: 135 symbols and 94 relationships.
