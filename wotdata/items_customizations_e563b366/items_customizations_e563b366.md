# items.customizations runtime API

- Module: items.customizations
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:46Z
- Symbols: 135
- Resources: 0

## Runtime symbols

### items.customizations

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 89, 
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

### items.customizations.ApplyArea.getAppliedCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.ApplyArea"
}

### items.customizations.AttachmentComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "owner_class": "items.customizations.AttachmentComponent"
}

### items.customizations.CamouflageComponent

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

### items.customizations.CamouflageComponent.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.CamouflageComponent"
}

### items.customizations.ComponentBinDeserializer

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

### items.customizations.ComponentBinDeserializer._ComponentBinDeserializer__decodeArray

- Kind: method
- Signature: (self, itemType, k, path, next, wanted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.ComponentBinDeserializer"
}

### items.customizations.ComponentBinDeserializer._ComponentBinDeserializer__decodeCustomType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.ComponentBinDeserializer"
}

### items.customizations.ComponentBinDeserializer._ComponentBinDeserializer__decodeString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.ComponentBinDeserializer"
}

### items.customizations.ComponentBinDeserializer.decode

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.ComponentBinDeserializer"
}

### items.customizations.ComponentBinDeserializer.hasItem

- Kind: method
- Signature: (self, data, path, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.ComponentBinDeserializer"
}

### items.customizations.ComponentXmlDeserializer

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

### items.customizations.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeArray

- Kind: method
- Signature: (self, itemType, ctx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.ComponentXmlDeserializer"
}

### items.customizations.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeCustomType

- Kind: method
- Signature: (self, customType, ctx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.ComponentXmlDeserializer"
}

### items.customizations.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeEnum

- Kind: method
- Signature: (self, value, enum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.ComponentXmlDeserializer"
}

### items.customizations.ComponentXmlDeserializer.decode

- Kind: method
- Signature: (self, itemType, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.ComponentXmlDeserializer"
}

### items.customizations.CustomizationOutfit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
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
  "owner_class": "items.customizations.CustomizationOutfit"
}

### items.customizations.CustomizationOutfit.applyDiff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.CustomizationOutfit"
}

### items.customizations.CustomizationOutfit.countComponents

- Kind: method
- Signature: (self, componentId, typeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.CustomizationOutfit"
}

### items.customizations.CustomizationOutfit.dismountComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.CustomizationOutfit"
}

### items.customizations.CustomizationOutfit.dismountUnsuitableComponents

- Kind: method
- Signature: (self, vehDescr, oldVehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.CustomizationOutfit"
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
  "owner_class": "items.customizations.CustomizationOutfit"
}

### items.customizations.CustomizationOutfit.getGunInsignias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.CustomizationOutfit"
}

### items.customizations.CustomizationOutfit.getInvisibilityCamouflageId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.CustomizationOutfit"
}

### items.customizations.CustomizationOutfit.makeCompDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.CustomizationOutfit"
}

### items.customizations.CustomizationOutfit.removeComponent

- Kind: method
- Signature: (self, componentId, typeId, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.CustomizationOutfit"
}

### items.customizations.CustomizationOutfit.removeComponents

- Kind: method
- Signature: (self, typeIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.CustomizationOutfit"
}

### items.customizations.CustomizationOutfit.shrinkAreaBitmask

- Kind: method
- Signature: (components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.CustomizationOutfit"
}

### items.customizations.CustomizationOutfit.slotIdToDict

- Kind: method
- Signature: (components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.CustomizationOutfit"
}

### items.customizations.CustomizationOutfit.wipe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.CustomizationOutfit"
}

### items.customizations.CustomizationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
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

### items.customizations.DecalComponent.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.DecalComponent"
}

### items.customizations.Dict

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
  "attribute_count": 4, 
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

### items.customizations.FieldType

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

### items.customizations.FieldType._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.FieldType"
}

### items.customizations.FieldType._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new FieldType object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.customizations.FieldType"
}

### items.customizations.FieldType._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new FieldType object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.customizations.FieldType"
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
  "attribute_count": 10, 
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
  "owner_class": "items.customizations.InsigniaComponent"
}

### items.customizations.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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
  "attribute_count": 11, 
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
  "attribute_count": 16, 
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
  "owner_class": "items.customizations.OutfitLogEntry"
}

### items.customizations.OutfitLogEntry._OutfitLogEntry__getCamouflageCd

- Kind: method
- Signature: (self, area)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.OutfitLogEntry"
}

### items.customizations.OutfitLogEntry._OutfitLogEntry__getDecalCd

- Kind: method
- Signature: (self, area)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.OutfitLogEntry"
}

### items.customizations.OutfitLogEntry._OutfitLogEntry__getItemCompDescr

- Kind: method
- Signature: (storage, area, cdFormatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.OutfitLogEntry"
}

### items.customizations.OutfitLogEntry._OutfitLogEntry__getItemCompDescrWithProgression

- Kind: method
- Signature: (storage, area, cdFormatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.OutfitLogEntry"
}

### items.customizations.OutfitLogEntry._OutfitLogEntry__getPaintCd

- Kind: method
- Signature: (self, area)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.OutfitLogEntry"
}

### items.customizations.OutfitLogEntry._OutfitLogEntry__getPersonalNumberCd

- Kind: method
- Signature: (self, area)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.OutfitLogEntry"
}

### items.customizations.OutfitLogEntry._OutfitLogEntry__getPersonalNumberData

- Kind: method
- Signature: (self, area)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.OutfitLogEntry"
}

### items.customizations.OutfitLogEntry._OutfitLogEntry__getProjectionDecalData

- Kind: method
- Signature: (self, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.OutfitLogEntry"
}

### items.customizations.OutfitLogEntry._OutfitLogEntry__getStatTrackersData

- Kind: method
- Signature: (self, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.OutfitLogEntry"
}

### items.customizations.OutfitLogEntry.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.OutfitLogEntry"
}

### items.customizations.PaintComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "owner_class": "items.customizations.PaintComponent"
}

### items.customizations.PersonalNumberComponent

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
  "owner_class": "items.customizations.PersonalNumberComponent"
}

### items.customizations.PersonalNumberComponent.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.PersonalNumberComponent"
}

### items.customizations.ProjectionDecalComponent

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

### items.customizations.ProjectionDecalComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.ProjectionDecalComponent"
}

### items.customizations.ProjectionDecalComponent.isMirroredHorizontally

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.ProjectionDecalComponent"
}

### items.customizations.ProjectionDecalComponent.isMirroredVertically

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.ProjectionDecalComponent"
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
  "attribute_count": 15, 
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
  "owner_class": "items.customizations.SeasonType"
}

### items.customizations.SequenceComponent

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

### items.customizations.SerializableComponent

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

### items.customizations.SerializableComponent._SerializableComponent__eq

- Kind: method
- Signature: (self, other, ignoreFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.SerializableComponent"
}

### items.customizations.SerializableComponent._SerializableComponent__writeStr

- Kind: method
- Signature: (self, stream)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.SerializableComponent"
}

### items.customizations.SerializableComponent.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.SerializableComponent"
}

### items.customizations.SerializableComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.SerializableComponent"
}

### items.customizations.SerializableComponent.to_dict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.SerializableComponent"
}

### items.customizations.SerializableComponent.weak_eq

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.customizations.SerializableComponent"
}

### items.customizations.SerializationException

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

### items.customizations.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "attribute_count": 14, 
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
  "owner_class": "items.customizations.TypeVar"
}

### items.customizations._clamp

- Kind: function
- Signature: (value, minValue, maxValue, limit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations._clamp16

- Kind: function
- Signature: (value, minValue, maxValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations._unclamp

- Kind: function
- Signature: (value, minValue, maxValue, limit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations._unclamp16

- Kind: function
- Signature: (value, minValue, maxValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.applyAreaEnumField

- Kind: function
- Signature: (default=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.arrayField

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.checkItemInCompDescr

- Kind: function
- Signature: (item, customizationElementCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.createNationalEmblemComponents

- Kind: function
- Signature: (vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.customArrayField

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.customFieldType

- Kind: function
- Signature: (customType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.decodeEnum

- Kind: function
- Signature: (value, enum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.getAllItemsFromOutfit

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.getBattleOutfit

- Kind: function
- Signature: (getter, vehType, arenaKind, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.getEditorOnlySection

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.getHullCamouflageCd

- Kind: function
- Signature: (outfitDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.getNationalEmblemsOutfit

- Kind: function
- Signature: (vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.getOutfitType

- Kind: function
- Signature: (arenaKind, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.getVehicleOutfit

- Kind: function
- Signature: (outfits, vehTypeDescr, outfitType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.intArrayField

- Kind: function
- Signature: (default=, flags=FieldFlags.NONE)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.intField

- Kind: function
- Signature: (default=0, nonXml=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.isEditedStyle

- Kind: function
- Signature: (outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.makeCompDescr

- Kind: function
- Signature: (customizationItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.makeLogOutfitValues

- Kind: function
- Signature: (outfitDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.optionsEnumField

- Kind: function
- Signature: (default=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.parseBattleOutfit

- Kind: function
- Signature: (outfit, cache, arenaKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.parseC11sComponentDescr

- Kind: function
- Signature: (customizationElementCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.parseCompDescr

- Kind: function
- Signature: (customizationElementCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.parseOutfitDescr

- Kind: function
- Signature: (outfitDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.round_py2_style_int

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.strField

- Kind: function
- Signature: (default=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.xmlOnlyApplyAreaEnumField

- Kind: function
- Signature: (default=0, flags=FieldFlags.NONE)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.xmlOnlyFloatArrayField

- Kind: function
- Signature: (default=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.xmlOnlyFloatField

- Kind: function
- Signature: (default=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.xmlOnlyIntField

- Kind: function
- Signature: (default=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customizations.xmlOnlyTagsField

- Kind: function
- Signature: (default=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-13T12:32:46Z | runtime_introspection | Read-only REPL inventory: 135 symbols and 94 relationships.
