# serializable_types.customizations.customization_outfit runtime API

- Module: serializable_types.customizations.customization_outfit
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:09Z
- Symbols: 103
- Resources: 0

## Runtime symbols

### serializable_types.customizations.customization_outfit

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "ApplyArea", 
    "AttachmentComponent", 
    "C11nSerializationTypes", 
    "CamouflageComponent", 
    "ComponentBinSerializer", 
    "CustomizationOutfit", 
    "CustomizationType", 
    "CustomizationTypeNames", 
    "DecalComponent", 
    "EMPTY_ITEM_ID", 
    "HIDDEN_CAMOUFLAGE_ID", 
    "InsigniaComponent", 
    "LOG_ERROR", 
    "NamedVector", 
    "OrderedDict", 
    "OrderedSet", 
    "PaintComponent", 
    "PersonalNumberComponent", 
    "ProjectionDecalComponent", 
    "ReflectionMetaclass", 
    "SequenceComponent", 
    "SerializableComponent", 
    "SoftException", 
    "StatTrackerComponent", 
    "TYPE_CHECKING", 
    "_setComponentsRegion", 
    "absolute_import", 
    "cn", 
    "customArrayField", 
    "defaultdict", 
    "getAllItemsFromOutfit", 
    "getDifferVehiclePartNames", 
    "intArrayField", 
    "intField", 
    "listitems", 
    "reduce", 
    "strField", 
    "viewitems", 
    "with_metaclass"
  ]
}

### serializable_types.customizations.customization_outfit.ApplyArea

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

### serializable_types.customizations.customization_outfit.ApplyArea.getAppliedCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.ApplyArea", 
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

### serializable_types.customizations.customization_outfit.AttachmentComponent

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

### serializable_types.customizations.customization_outfit.AttachmentComponent.isRotated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serializable_types.customizations.customization_outfit.AttachmentComponent"
}

### serializable_types.customizations.customization_outfit.AttachmentComponent.setScaleFactorId

- Kind: method
- Signature: (self, itemScaleFactorId, slotScaleFactorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.AttachmentComponent", 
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

### serializable_types.customizations.customization_outfit.C11nSerializationTypes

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

### serializable_types.customizations.customization_outfit.CamouflageComponent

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

### serializable_types.customizations.customization_outfit.CamouflageComponent.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.CamouflageComponent", 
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

### serializable_types.customizations.customization_outfit.ComponentBinSerializer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ComponentBinSerializer__serialize", 
    "_ComponentBinSerializer__serializeArray", 
    "_ComponentBinSerializer__serializeCustomType", 
    "_ComponentBinSerializer__serializeString", 
    "serialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### serializable_types.customizations.customization_outfit.ComponentBinSerializer._ComponentBinSerializer__serialize

- Kind: method
- Signature: (self, value, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.ComponentBinSerializer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "itemType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/component_bin_serializer.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.ComponentBinSerializer._ComponentBinSerializer__serializeArray

- Kind: method
- Signature: (self, value, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.ComponentBinSerializer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "itemType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/component_bin_serializer.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.ComponentBinSerializer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "obj"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/component_bin_serializer.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.ComponentBinSerializer._ComponentBinSerializer__serializeString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.ComponentBinSerializer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/component_bin_serializer.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.ComponentBinSerializer.serialize

- Kind: method
- Signature: (self, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.ComponentBinSerializer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "target"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/component_bin_serializer.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.CustomizationOutfit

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

### serializable_types.customizations.customization_outfit.CustomizationOutfit.applyAreaBitmaskToDict

- Kind: method
- Signature: (components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit", 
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

### serializable_types.customizations.customization_outfit.CustomizationOutfit.applyDiff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit", 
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

### serializable_types.customizations.customization_outfit.CustomizationOutfit.countComponents

- Kind: method
- Signature: (self, componentId, typeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit", 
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

### serializable_types.customizations.customization_outfit.CustomizationOutfit.dismountComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit", 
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

### serializable_types.customizations.customization_outfit.CustomizationOutfit.dismountUnsuitableComponents

- Kind: method
- Signature: (self, vehDescr, oldVehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit", 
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

### serializable_types.customizations.customization_outfit.CustomizationOutfit.empty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit"
}

### serializable_types.customizations.customization_outfit.CustomizationOutfit.getDiff

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit", 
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

### serializable_types.customizations.customization_outfit.CustomizationOutfit.getGunInsignias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit", 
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

### serializable_types.customizations.customization_outfit.CustomizationOutfit.getInvisibilityCamouflageId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit", 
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

### serializable_types.customizations.customization_outfit.CustomizationOutfit.makeCompDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit", 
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

### serializable_types.customizations.customization_outfit.CustomizationOutfit.removeComponent

- Kind: method
- Signature: (self, componentId, typeId, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit", 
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

### serializable_types.customizations.customization_outfit.CustomizationOutfit.removeComponents

- Kind: method
- Signature: (self, typeIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit", 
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

### serializable_types.customizations.customization_outfit.CustomizationOutfit.shrinkAreaBitmask

- Kind: method
- Signature: (components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit", 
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

### serializable_types.customizations.customization_outfit.CustomizationOutfit.slotIdToDict

- Kind: method
- Signature: (components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit", 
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

### serializable_types.customizations.customization_outfit.CustomizationOutfit.wipe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit", 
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

### serializable_types.customizations.customization_outfit.CustomizationType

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

### serializable_types.customizations.customization_outfit.DecalComponent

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

### serializable_types.customizations.customization_outfit.DecalComponent.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.DecalComponent", 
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

### serializable_types.customizations.customization_outfit.EMPTY_ITEM_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### serializable_types.customizations.customization_outfit.HIDDEN_CAMOUFLAGE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### serializable_types.customizations.customization_outfit.InsigniaComponent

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

### serializable_types.customizations.customization_outfit.InsigniaComponent.isGunInsignia

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.InsigniaComponent", 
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

### serializable_types.customizations.customization_outfit.LOG_ERROR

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

### serializable_types.customizations.customization_outfit.NamedVector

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

### serializable_types.customizations.customization_outfit.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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

### serializable_types.customizations.customization_outfit.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16467, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedDict", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### serializable_types.customizations.customization_outfit.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.OrderedSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "add", 
    "clear", 
    "difference", 
    "difference_update", 
    "discard", 
    "insert", 
    "intersection", 
    "intersection_update", 
    "remove", 
    "symmetric_difference", 
    "symmetric_difference_update", 
    "union", 
    "update"
  ], 
  "bases": [
    "__builtin__.set"
  ]
}

### serializable_types.customizations.customization_outfit.OrderedSet.add

- Kind: method
- Signature: (self, element)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "element"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/data_structures.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.OrderedSet.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedSet", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/data_structures.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.OrderedSet.difference

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/data_structures.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.OrderedSet.difference_update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/data_structures.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.OrderedSet.discard

- Kind: method
- Signature: (self, element)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "element"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/data_structures.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.OrderedSet.insert

- Kind: method
- Signature: (self, pos, element)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedSet", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pos", 
      "element"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/data_structures.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.OrderedSet.intersection

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/data_structures.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.OrderedSet.intersection_update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/data_structures.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.OrderedSet.remove

- Kind: method
- Signature: (self, element)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "element"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/data_structures.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.OrderedSet.symmetric_difference

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/data_structures.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.OrderedSet.symmetric_difference_update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/data_structures.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.OrderedSet.union

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/data_structures.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.OrderedSet.update

- Kind: method
- Signature: (self, iterable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iterable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/data_structures.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.PaintComponent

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

### serializable_types.customizations.customization_outfit.PaintComponent.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.PaintComponent", 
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

### serializable_types.customizations.customization_outfit.PersonalNumberComponent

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

### serializable_types.customizations.customization_outfit.PersonalNumberComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.PersonalNumberComponent", 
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

### serializable_types.customizations.customization_outfit.PersonalNumberComponent.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.PersonalNumberComponent", 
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

### serializable_types.customizations.customization_outfit.ProjectionDecalComponent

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

### serializable_types.customizations.customization_outfit.ProjectionDecalComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.ProjectionDecalComponent", 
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

### serializable_types.customizations.customization_outfit.ProjectionDecalComponent.isMirroredHorizontally

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.ProjectionDecalComponent", 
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

### serializable_types.customizations.customization_outfit.ProjectionDecalComponent.isMirroredVertically

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.ProjectionDecalComponent", 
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

### serializable_types.customizations.customization_outfit.ProjectionDecalComponent.matchingTag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serializable_types.customizations.customization_outfit.ProjectionDecalComponent"
}

### serializable_types.customizations.customization_outfit.ReflectionMetaclass

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

type(object) -> the object's type
type(name, bases, dict) -> a new type

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "mro"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### serializable_types.customizations.customization_outfit.SequenceComponent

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

### serializable_types.customizations.customization_outfit.SerializableComponent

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

### serializable_types.customizations.customization_outfit.SerializableComponent._SerializableComponent__eq

- Kind: method
- Signature: (self, other, ignoreFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.SerializableComponent", 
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

### serializable_types.customizations.customization_outfit.SerializableComponent._SerializableComponent__writeStr

- Kind: method
- Signature: (self, stream)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.SerializableComponent", 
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

### serializable_types.customizations.customization_outfit.SerializableComponent.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.SerializableComponent", 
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

### serializable_types.customizations.customization_outfit.SerializableComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.SerializableComponent", 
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

### serializable_types.customizations.customization_outfit.SerializableComponent.to_dict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.SerializableComponent", 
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

### serializable_types.customizations.customization_outfit.SerializableComponent.weak_eq

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.customization_outfit.SerializableComponent", 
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

### serializable_types.customizations.customization_outfit.SoftException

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

### serializable_types.customizations.customization_outfit.StatTrackerComponent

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

### serializable_types.customizations.customization_outfit.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### serializable_types.customizations.customization_outfit._setComponentsRegion

- Kind: function
- Signature: (component, region)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "component", 
      "region"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.customArrayField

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

### serializable_types.customizations.customization_outfit.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### serializable_types.customizations.customization_outfit.getAllItemsFromOutfit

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

### serializable_types.customizations.customization_outfit.getDifferVehiclePartNames

- Kind: function
- Signature: (newVehDescr, oldVehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "newVehDescr", 
      "oldVehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.intArrayField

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

### serializable_types.customizations.customization_outfit.intField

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

### serializable_types.customizations.customization_outfit.listitems

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serializable_types.customizations.customization_outfit.reduce

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

reduce(function, sequence[, initial]) -> value

Apply a function of two arguments cumulatively to the items of a sequence,
from left to right, so as to reduce the sequence to a single value.
For example, reduce(lambda x, y: x+y, [1, 2, 3, 4, 5]) calculates
((((1+2)+3)+4)+5).  If initial is present, it is placed before the items
of the sequence in the calculation, and serves as a default when the
sequence is empty.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "reduce(function, sequence[, initial]) -> value\n\nApply a function of two arguments cumulatively to the items of a sequence,\nfrom left to right, so as to reduce the sequence to a single value.\nFor example, reduce(lambda x, y: x+y, [1, 2, 3, 4, 5]) calculates\n((((1+2)+3)+4)+5).  If initial is present, it is placed before the items\nof the sequence in the calculation, and serves as a default when the\nsequence is empty.", 
    "kind": "native_callable"
  }
}

### serializable_types.customizations.customization_outfit.strField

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

### serializable_types.customizations.customization_outfit.viewitems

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

### serializable_types.customizations.customization_outfit.with_metaclass

- Kind: function
- Signature: (meta, *bases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "meta"
    ], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/common/py2to3/patched_future.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- serializable_types.customizations.customization_outfit.ApplyArea — DECLARES_METHOD → serializable_types.customizations.customization_outfit.ApplyArea.getAppliedCount (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.ApplyArea — INHERITS → __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.AttachmentComponent — DECLARES_METHOD → serializable_types.customizations.customization_outfit.AttachmentComponent.setScaleFactorId (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.AttachmentComponent — DECLARES_PROPERTY → serializable_types.customizations.customization_outfit.AttachmentComponent.isRotated (Runtime property descriptor)
- serializable_types.customizations.customization_outfit.AttachmentComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.C11nSerializationTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.CamouflageComponent — DECLARES_METHOD → serializable_types.customizations.customization_outfit.CamouflageComponent.toDict (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CamouflageComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.ComponentBinSerializer — DECLARES_METHOD → serializable_types.customizations.customization_outfit.ComponentBinSerializer._ComponentBinSerializer__serialize (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.ComponentBinSerializer — DECLARES_METHOD → serializable_types.customizations.customization_outfit.ComponentBinSerializer._ComponentBinSerializer__serializeArray (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.ComponentBinSerializer — DECLARES_METHOD → serializable_types.customizations.customization_outfit.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.ComponentBinSerializer — DECLARES_METHOD → serializable_types.customizations.customization_outfit.ComponentBinSerializer._ComponentBinSerializer__serializeString (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.ComponentBinSerializer — DECLARES_METHOD → serializable_types.customizations.customization_outfit.ComponentBinSerializer.serialize (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.ComponentBinSerializer — INHERITS → __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.CustomizationOutfit — DECLARES_METHOD → serializable_types.customizations.customization_outfit.CustomizationOutfit.applyAreaBitmaskToDict (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CustomizationOutfit — DECLARES_METHOD → serializable_types.customizations.customization_outfit.CustomizationOutfit.applyDiff (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CustomizationOutfit — DECLARES_METHOD → serializable_types.customizations.customization_outfit.CustomizationOutfit.countComponents (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CustomizationOutfit — DECLARES_METHOD → serializable_types.customizations.customization_outfit.CustomizationOutfit.dismountComponents (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CustomizationOutfit — DECLARES_METHOD → serializable_types.customizations.customization_outfit.CustomizationOutfit.dismountUnsuitableComponents (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CustomizationOutfit — DECLARES_METHOD → serializable_types.customizations.customization_outfit.CustomizationOutfit.getDiff (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CustomizationOutfit — DECLARES_METHOD → serializable_types.customizations.customization_outfit.CustomizationOutfit.getGunInsignias (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CustomizationOutfit — DECLARES_METHOD → serializable_types.customizations.customization_outfit.CustomizationOutfit.getInvisibilityCamouflageId (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CustomizationOutfit — DECLARES_METHOD → serializable_types.customizations.customization_outfit.CustomizationOutfit.makeCompDescr (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CustomizationOutfit — DECLARES_METHOD → serializable_types.customizations.customization_outfit.CustomizationOutfit.removeComponent (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CustomizationOutfit — DECLARES_METHOD → serializable_types.customizations.customization_outfit.CustomizationOutfit.removeComponents (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CustomizationOutfit — DECLARES_METHOD → serializable_types.customizations.customization_outfit.CustomizationOutfit.shrinkAreaBitmask (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CustomizationOutfit — DECLARES_METHOD → serializable_types.customizations.customization_outfit.CustomizationOutfit.slotIdToDict (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CustomizationOutfit — DECLARES_METHOD → serializable_types.customizations.customization_outfit.CustomizationOutfit.wipe (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CustomizationOutfit — DECLARES_PROPERTY → serializable_types.customizations.customization_outfit.CustomizationOutfit.empty (Runtime property descriptor)
- serializable_types.customizations.customization_outfit.CustomizationOutfit — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.CustomizationType — INHERITS → __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.DecalComponent — DECLARES_METHOD → serializable_types.customizations.customization_outfit.DecalComponent.toDict (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.DecalComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.InsigniaComponent — DECLARES_METHOD → serializable_types.customizations.customization_outfit.InsigniaComponent.isGunInsignia (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.InsigniaComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.NamedVector — INHERITS → collections.defaultdict (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.OrderedDict — DECLARES_METHOD → serializable_types.customizations.customization_outfit.OrderedDict.clear (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedDict — DECLARES_METHOD → serializable_types.customizations.customization_outfit.OrderedDict.copy (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedDict — DECLARES_METHOD → serializable_types.customizations.customization_outfit.OrderedDict.fromkeys (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedDict — DECLARES_METHOD → serializable_types.customizations.customization_outfit.OrderedDict.items (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedDict — DECLARES_METHOD → serializable_types.customizations.customization_outfit.OrderedDict.iteritems (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedDict — DECLARES_METHOD → serializable_types.customizations.customization_outfit.OrderedDict.iterkeys (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedDict — DECLARES_METHOD → serializable_types.customizations.customization_outfit.OrderedDict.itervalues (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedDict — DECLARES_METHOD → serializable_types.customizations.customization_outfit.OrderedDict.keys (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedDict — DECLARES_METHOD → serializable_types.customizations.customization_outfit.OrderedDict.move_to_end (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedDict — DECLARES_METHOD → serializable_types.customizations.customization_outfit.OrderedDict.pop (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedDict — DECLARES_METHOD → serializable_types.customizations.customization_outfit.OrderedDict.popitem (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedDict — DECLARES_METHOD → serializable_types.customizations.customization_outfit.OrderedDict.setdefault (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedDict — DECLARES_METHOD → serializable_types.customizations.customization_outfit.OrderedDict.update (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedDict — DECLARES_METHOD → serializable_types.customizations.customization_outfit.OrderedDict.values (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.OrderedSet — DECLARES_METHOD → serializable_types.customizations.customization_outfit.OrderedSet.add (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedSet — DECLARES_METHOD → serializable_types.customizations.customization_outfit.OrderedSet.clear (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedSet — DECLARES_METHOD → serializable_types.customizations.customization_outfit.OrderedSet.difference (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedSet — DECLARES_METHOD → serializable_types.customizations.customization_outfit.OrderedSet.difference_update (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedSet — DECLARES_METHOD → serializable_types.customizations.customization_outfit.OrderedSet.discard (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedSet — DECLARES_METHOD → serializable_types.customizations.customization_outfit.OrderedSet.insert (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedSet — DECLARES_METHOD → serializable_types.customizations.customization_outfit.OrderedSet.intersection (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedSet — DECLARES_METHOD → serializable_types.customizations.customization_outfit.OrderedSet.intersection_update (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedSet — DECLARES_METHOD → serializable_types.customizations.customization_outfit.OrderedSet.remove (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedSet — DECLARES_METHOD → serializable_types.customizations.customization_outfit.OrderedSet.symmetric_difference (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedSet — DECLARES_METHOD → serializable_types.customizations.customization_outfit.OrderedSet.symmetric_difference_update (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedSet — DECLARES_METHOD → serializable_types.customizations.customization_outfit.OrderedSet.union (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedSet — DECLARES_METHOD → serializable_types.customizations.customization_outfit.OrderedSet.update (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedSet — INHERITS → __builtin__.set (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.PaintComponent — DECLARES_METHOD → serializable_types.customizations.customization_outfit.PaintComponent.toDict (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.PaintComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.PersonalNumberComponent — DECLARES_METHOD → serializable_types.customizations.customization_outfit.PersonalNumberComponent.isFilled (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.PersonalNumberComponent — DECLARES_METHOD → serializable_types.customizations.customization_outfit.PersonalNumberComponent.toDict (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.PersonalNumberComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.ProjectionDecalComponent — DECLARES_METHOD → serializable_types.customizations.customization_outfit.ProjectionDecalComponent.isFilled (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.ProjectionDecalComponent — DECLARES_METHOD → serializable_types.customizations.customization_outfit.ProjectionDecalComponent.isMirroredHorizontally (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.ProjectionDecalComponent — DECLARES_METHOD → serializable_types.customizations.customization_outfit.ProjectionDecalComponent.isMirroredVertically (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.ProjectionDecalComponent — DECLARES_PROPERTY → serializable_types.customizations.customization_outfit.ProjectionDecalComponent.matchingTag (Runtime property descriptor)
- serializable_types.customizations.customization_outfit.ProjectionDecalComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.ReflectionMetaclass — INHERITS → __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.SequenceComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.customization_outfit.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.customization_outfit.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.customization_outfit.SerializableComponent.copy (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.customization_outfit.SerializableComponent.isFilled (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.customization_outfit.SerializableComponent.to_dict (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.SerializableComponent — DECLARES_METHOD → serializable_types.customizations.customization_outfit.SerializableComponent.weak_eq (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.SerializableComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.StatTrackerComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- serializable_types.customizations.customization_outfit — IMPORTS → items.components.c11n_components (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:09Z | runtime_introspection | Read-only REPL inventory: 103 symbols and 89 relationships.
