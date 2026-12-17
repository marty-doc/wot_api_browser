# vehicle_outfit.outfit runtime API

- Module: vehicle_outfit.outfit
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:14Z
- Symbols: 140
- Resources: 0

## Runtime symbols

### vehicle_outfit.outfit

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "ANCHOR_TYPE_TO_SLOT_TYPE_MAP", 
    "ApplyArea", 
    "Area", 
    "Counter", 
    "CustomizationDisplayType", 
    "CustomizationOutfit", 
    "CustomizationType", 
    "EditableStyleDiff", 
    "GUI_ITEM_TYPE", 
    "HasStrCD", 
    "IS_EDITOR", 
    "MAX_PROJECTION_DECALS", 
    "MultiSlot", 
    "Outfit", 
    "OutfitContainer", 
    "ProjectionDecalsMultiSlot", 
    "REGIONS_BY_SLOT_TYPE", 
    "SLOT_TYPES", 
    "SLOT_TYPE_TO_ANCHOR_TYPE_MAP", 
    "SoftException", 
    "TankPartIndexes", 
    "VehicleDescr", 
    "absolute_import", 
    "getItemByCompactDescr", 
    "isEmpty", 
    "makeIntCompactDescrByID", 
    "namedtuple", 
    "parseOutfitDescr", 
    "scaffold", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### vehicle_outfit.outfit.ApplyArea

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

### vehicle_outfit.outfit.ApplyArea.getAppliedCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.ApplyArea", 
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

### vehicle_outfit.outfit.Area

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "MISC", 
    "TANK_PARTS"
  ], 
  "bases": [
    "vehicle_systems.tankStructure.TankPartIndexes"
  ]
}

### vehicle_outfit.outfit.Counter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "copy", 
    "elements", 
    "fromkeys", 
    "most_common", 
    "subtract", 
    "update"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### vehicle_outfit.outfit.Counter.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Counter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Counter.elements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Counter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Counter.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Counter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "v"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Counter.most_common

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Counter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "n"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Counter.subtract

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Counter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### vehicle_outfit.outfit.Counter.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Counter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### vehicle_outfit.outfit.CustomizationDisplayType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FANTASTICAL", 
    "HISTORICAL", 
    "NON_HISTORICAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_outfit.outfit.CustomizationOutfit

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

### vehicle_outfit.outfit.CustomizationOutfit.applyAreaBitmaskToDict

- Kind: method
- Signature: (components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit", 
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

### vehicle_outfit.outfit.CustomizationOutfit.applyDiff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit", 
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

### vehicle_outfit.outfit.CustomizationOutfit.countComponents

- Kind: method
- Signature: (self, componentId, typeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit", 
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

### vehicle_outfit.outfit.CustomizationOutfit.dismountComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit", 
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

### vehicle_outfit.outfit.CustomizationOutfit.dismountUnsuitableComponents

- Kind: method
- Signature: (self, vehDescr, oldVehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit", 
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

### vehicle_outfit.outfit.CustomizationOutfit.empty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit"
}

### vehicle_outfit.outfit.CustomizationOutfit.getDiff

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit", 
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

### vehicle_outfit.outfit.CustomizationOutfit.getGunInsignias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit", 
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

### vehicle_outfit.outfit.CustomizationOutfit.getInvisibilityCamouflageId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit", 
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

### vehicle_outfit.outfit.CustomizationOutfit.makeCompDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit", 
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

### vehicle_outfit.outfit.CustomizationOutfit.removeComponent

- Kind: method
- Signature: (self, componentId, typeId, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit", 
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

### vehicle_outfit.outfit.CustomizationOutfit.removeComponents

- Kind: method
- Signature: (self, typeIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit", 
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

### vehicle_outfit.outfit.CustomizationOutfit.shrinkAreaBitmask

- Kind: method
- Signature: (components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit", 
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

### vehicle_outfit.outfit.CustomizationOutfit.slotIdToDict

- Kind: method
- Signature: (components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit", 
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

### vehicle_outfit.outfit.CustomizationOutfit.wipe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit", 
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

### vehicle_outfit.outfit.CustomizationType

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

### vehicle_outfit.outfit.EditableStyleDiff

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

EditableStyleDiff(applied, removed)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "applied", 
    "removed"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_outfit.outfit.EditableStyleDiff._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.EditableStyleDiff", 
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

### vehicle_outfit.outfit.EditableStyleDiff._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new EditableStyleDiff object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.EditableStyleDiff", 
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

### vehicle_outfit.outfit.EditableStyleDiff._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new EditableStyleDiff object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.EditableStyleDiff", 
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

### vehicle_outfit.outfit.EditableStyleDiff.applied

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.EditableStyleDiff"
}

### vehicle_outfit.outfit.EditableStyleDiff.removed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.EditableStyleDiff"
}

### vehicle_outfit.outfit.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### vehicle_outfit.outfit.HasStrCD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "strCD", 
    "strCompactDescr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_outfit.outfit.HasStrCD.strCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.HasStrCD"
}

### vehicle_outfit.outfit.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### vehicle_outfit.outfit.MAX_PROJECTION_DECALS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicle_outfit.outfit.MultiSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_MultiSlot__isItemFitSlot", 
    "_cloneEmpty", 
    "_items", 
    "_locks", 
    "_regions", 
    "_slotTypes", 
    "_validateType", 
    "adjust", 
    "capacity", 
    "clear", 
    "diff", 
    "discard", 
    "getComponent", 
    "getItemCD", 
    "getRegions", 
    "getSlotData", 
    "getTypes", 
    "isEmpty", 
    "isEqual", 
    "isLocked", 
    "items", 
    "lock", 
    "remove", 
    "set", 
    "values"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_outfit.outfit.MultiSlot._MultiSlot__isItemFitSlot

- Kind: method
- Signature: (self, itemDescriptor, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.MultiSlot", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemDescriptor", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.MultiSlot._cloneEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.MultiSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.MultiSlot._validateType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.MultiSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 536, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.MultiSlot.adjust

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.MultiSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.MultiSlot.capacity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.MultiSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.MultiSlot.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.MultiSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.MultiSlot.diff

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.MultiSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.MultiSlot.discard

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.MultiSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.MultiSlot.getComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.MultiSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.MultiSlot.getItemCD

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.MultiSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.MultiSlot.getRegions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.MultiSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.MultiSlot.getSlotData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.MultiSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.MultiSlot.getTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.MultiSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.MultiSlot.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.MultiSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.MultiSlot.isEqual

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.MultiSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.MultiSlot.isLocked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.MultiSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.MultiSlot.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.MultiSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "customizationTypes"
    ], 
    "code_flags": 16483, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.MultiSlot.lock

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.MultiSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.MultiSlot.remove

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.MultiSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.MultiSlot.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.MultiSlot", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCD", 
      "idx", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.MultiSlot.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.MultiSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Outfit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "_Outfit__getTypeRegions", 
    "_Outfit__itemsCounter", 
    "_Outfit__styleProgressionLevel", 
    "_Outfit__styleSerialNumber", 
    "_construct", 
    "_containers", 
    "_id", 
    "_originalCDT", 
    "_styleDescr", 
    "_validateVehicle", 
    "_vehicleCD", 
    "adjust", 
    "chassis", 
    "clear", 
    "containers", 
    "copy", 
    "customizationDisplayType", 
    "diff", 
    "discard", 
    "getContainer", 
    "gun", 
    "has", 
    "hull", 
    "id", 
    "invalidate", 
    "invalidateItemsCounter", 
    "isEmpty", 
    "isEqual", 
    "items", 
    "itemsCounter", 
    "itemsFull", 
    "misc", 
    "modelsSet", 
    "originalCustomizationDisplayType", 
    "pack", 
    "patch", 
    "progressionLevel", 
    "removePreview", 
    "removeStyle", 
    "serialNumber", 
    "setContainer", 
    "setProgressionLevel", 
    "setSerialNumber", 
    "slots", 
    "slotsData", 
    "style", 
    "turret", 
    "vehicleCD"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.HasStrCD"
  ]
}

### vehicle_outfit.outfit.Outfit._Outfit__getTypeRegions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Outfit", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleDescriptor", 
      "type", 
      "vehiclePartIds"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Outfit._construct

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Outfit._validateVehicle

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Outfit.adjust

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Outfit.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

### vehicle_outfit.outfit.Outfit.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Outfit.containers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Outfit.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Outfit.customizationDisplayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Outfit.diff

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Outfit.discard

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Outfit.getContainer

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Outfit.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

### vehicle_outfit.outfit.Outfit.has

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Outfit.hull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

### vehicle_outfit.outfit.Outfit.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

### vehicle_outfit.outfit.Outfit.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Outfit.invalidateItemsCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Outfit.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Outfit.isEqual

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Outfit.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Outfit.itemsCounter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

### vehicle_outfit.outfit.Outfit.itemsFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Outfit.misc

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

### vehicle_outfit.outfit.Outfit.modelsSet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

### vehicle_outfit.outfit.Outfit.originalCustomizationDisplayType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

### vehicle_outfit.outfit.Outfit.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Outfit.patch

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Outfit.progressionLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

### vehicle_outfit.outfit.Outfit.removePreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Outfit.removeStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Outfit.serialNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

### vehicle_outfit.outfit.Outfit.setContainer

- Kind: method
- Signature: (self, areaID, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Outfit", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "areaID", 
      "container"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Outfit.setProgressionLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Outfit.setSerialNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Outfit.slots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Outfit.slotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.Outfit.style

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

### vehicle_outfit.outfit.Outfit.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

### vehicle_outfit.outfit.Outfit.vehicleCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

### vehicle_outfit.outfit.OutfitContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_areaID", 
    "_slots", 
    "adjust", 
    "clear", 
    "diff", 
    "discard", 
    "getAreaID", 
    "invalidate", 
    "pack", 
    "removePreview", 
    "setSlotFor", 
    "slotFor", 
    "slots", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_outfit.outfit.OutfitContainer.adjust

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.OutfitContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.OutfitContainer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.OutfitContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.OutfitContainer.diff

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.OutfitContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.OutfitContainer.discard

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.OutfitContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.OutfitContainer.getAreaID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.OutfitContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.OutfitContainer.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.OutfitContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.OutfitContainer.pack

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.OutfitContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.OutfitContainer.removePreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.OutfitContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.OutfitContainer.setSlotFor

- Kind: method
- Signature: (self, itemTypeID, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.OutfitContainer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.OutfitContainer.slotFor

- Kind: method
- Signature: (self, itemTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.OutfitContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.OutfitContainer.slots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.OutfitContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.OutfitContainer.unpack

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.OutfitContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.ProjectionDecalsMultiSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_cloneEmpty", 
    "_limit", 
    "_order", 
    "add", 
    "adjust", 
    "clear", 
    "diff", 
    "discard", 
    "order", 
    "remove", 
    "reorder", 
    "set", 
    "sortByTags"
  ], 
  "bases": [
    "vehicle_outfit.containers.MultiSlot"
  ]
}

### vehicle_outfit.outfit.ProjectionDecalsMultiSlot._cloneEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.ProjectionDecalsMultiSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.ProjectionDecalsMultiSlot.add

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.ProjectionDecalsMultiSlot", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCD", 
      "region", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.ProjectionDecalsMultiSlot.adjust

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.ProjectionDecalsMultiSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.ProjectionDecalsMultiSlot.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.ProjectionDecalsMultiSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.ProjectionDecalsMultiSlot.diff

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.ProjectionDecalsMultiSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 616, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.ProjectionDecalsMultiSlot.discard

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.ProjectionDecalsMultiSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.ProjectionDecalsMultiSlot.order

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.ProjectionDecalsMultiSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.ProjectionDecalsMultiSlot.remove

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.ProjectionDecalsMultiSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.ProjectionDecalsMultiSlot.reorder

- Kind: method
- Signature: (self, order)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.ProjectionDecalsMultiSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "order"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.ProjectionDecalsMultiSlot.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.ProjectionDecalsMultiSlot", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCD", 
      "idx", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.ProjectionDecalsMultiSlot.sortByTags

- Kind: method
- Signature: (self, slotsDescriptionsMap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.ProjectionDecalsMultiSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotsDescriptionsMap"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.SoftException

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

### vehicle_outfit.outfit.TankPartIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_outfit.outfit.TankPartIndexes.getName

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.outfit.TankPartIndexes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.VehicleDescr

- Kind: function
- Signature: (compactDescr=, typeID=, typeName=, xmlPath=, extData=, forceUpdateAttrs=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "compactDescr", 
      "typeID", 
      "typeName", 
      "xmlPath", 
      "extData", 
      "forceUpdateAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2928, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.getItemByCompactDescr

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
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.isEmpty

- Kind: function
- Signature: (sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "sequence"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.makeIntCompactDescrByID

- Kind: function
- Signature: (itemTypeName, nationID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "itemTypeName", 
      "nationID", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.namedtuple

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

### vehicle_outfit.outfit.parseOutfitDescr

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

### vehicle_outfit.outfit.scaffold

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.outfit.viewitems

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

### vehicle_outfit.outfit.viewvalues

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
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicle_outfit.outfit.ApplyArea — DECLARES_METHOD → vehicle_outfit.outfit.ApplyArea.getAppliedCount (Runtime class dictionary)
- vehicle_outfit.outfit.ApplyArea — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_outfit.outfit.Area — INHERITS → vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- vehicle_outfit.outfit.Counter — DECLARES_METHOD → vehicle_outfit.outfit.Counter.copy (Runtime class dictionary)
- vehicle_outfit.outfit.Counter — DECLARES_METHOD → vehicle_outfit.outfit.Counter.elements (Runtime class dictionary)
- vehicle_outfit.outfit.Counter — DECLARES_METHOD → vehicle_outfit.outfit.Counter.fromkeys (Runtime class dictionary)
- vehicle_outfit.outfit.Counter — DECLARES_METHOD → vehicle_outfit.outfit.Counter.most_common (Runtime class dictionary)
- vehicle_outfit.outfit.Counter — DECLARES_METHOD → vehicle_outfit.outfit.Counter.subtract (Runtime class dictionary)
- vehicle_outfit.outfit.Counter — DECLARES_METHOD → vehicle_outfit.outfit.Counter.update (Runtime class dictionary)
- vehicle_outfit.outfit.Counter — INHERITS → __builtin__.dict (Runtime class __bases__)
- vehicle_outfit.outfit.CustomizationDisplayType — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_outfit.outfit.CustomizationOutfit — DECLARES_METHOD → vehicle_outfit.outfit.CustomizationOutfit.applyAreaBitmaskToDict (Runtime class dictionary)
- vehicle_outfit.outfit.CustomizationOutfit — DECLARES_METHOD → vehicle_outfit.outfit.CustomizationOutfit.applyDiff (Runtime class dictionary)
- vehicle_outfit.outfit.CustomizationOutfit — DECLARES_METHOD → vehicle_outfit.outfit.CustomizationOutfit.countComponents (Runtime class dictionary)
- vehicle_outfit.outfit.CustomizationOutfit — DECLARES_METHOD → vehicle_outfit.outfit.CustomizationOutfit.dismountComponents (Runtime class dictionary)
- vehicle_outfit.outfit.CustomizationOutfit — DECLARES_METHOD → vehicle_outfit.outfit.CustomizationOutfit.dismountUnsuitableComponents (Runtime class dictionary)
- vehicle_outfit.outfit.CustomizationOutfit — DECLARES_METHOD → vehicle_outfit.outfit.CustomizationOutfit.getDiff (Runtime class dictionary)
- vehicle_outfit.outfit.CustomizationOutfit — DECLARES_METHOD → vehicle_outfit.outfit.CustomizationOutfit.getGunInsignias (Runtime class dictionary)
- vehicle_outfit.outfit.CustomizationOutfit — DECLARES_METHOD → vehicle_outfit.outfit.CustomizationOutfit.getInvisibilityCamouflageId (Runtime class dictionary)
- vehicle_outfit.outfit.CustomizationOutfit — DECLARES_METHOD → vehicle_outfit.outfit.CustomizationOutfit.makeCompDescr (Runtime class dictionary)
- vehicle_outfit.outfit.CustomizationOutfit — DECLARES_METHOD → vehicle_outfit.outfit.CustomizationOutfit.removeComponent (Runtime class dictionary)
- vehicle_outfit.outfit.CustomizationOutfit — DECLARES_METHOD → vehicle_outfit.outfit.CustomizationOutfit.removeComponents (Runtime class dictionary)
- vehicle_outfit.outfit.CustomizationOutfit — DECLARES_METHOD → vehicle_outfit.outfit.CustomizationOutfit.shrinkAreaBitmask (Runtime class dictionary)
- vehicle_outfit.outfit.CustomizationOutfit — DECLARES_METHOD → vehicle_outfit.outfit.CustomizationOutfit.slotIdToDict (Runtime class dictionary)
- vehicle_outfit.outfit.CustomizationOutfit — DECLARES_METHOD → vehicle_outfit.outfit.CustomizationOutfit.wipe (Runtime class dictionary)
- vehicle_outfit.outfit.CustomizationOutfit — DECLARES_PROPERTY → vehicle_outfit.outfit.CustomizationOutfit.empty (Runtime property descriptor)
- vehicle_outfit.outfit.CustomizationOutfit — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_outfit.outfit.CustomizationType — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_outfit.outfit.EditableStyleDiff — DECLARES_METHOD → vehicle_outfit.outfit.EditableStyleDiff._asdict (Runtime class dictionary)
- vehicle_outfit.outfit.EditableStyleDiff — DECLARES_METHOD → vehicle_outfit.outfit.EditableStyleDiff._make (Runtime class dictionary)
- vehicle_outfit.outfit.EditableStyleDiff — DECLARES_METHOD → vehicle_outfit.outfit.EditableStyleDiff._replace (Runtime class dictionary)
- vehicle_outfit.outfit.EditableStyleDiff — DECLARES_PROPERTY → vehicle_outfit.outfit.EditableStyleDiff.applied (Runtime property descriptor)
- vehicle_outfit.outfit.EditableStyleDiff — DECLARES_PROPERTY → vehicle_outfit.outfit.EditableStyleDiff.removed (Runtime property descriptor)
- vehicle_outfit.outfit.EditableStyleDiff — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_outfit.outfit.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- vehicle_outfit.outfit.HasStrCD — DECLARES_PROPERTY → vehicle_outfit.outfit.HasStrCD.strCD (Runtime property descriptor)
- vehicle_outfit.outfit.HasStrCD — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_outfit.outfit.MultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.MultiSlot._MultiSlot__isItemFitSlot (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.MultiSlot._cloneEmpty (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.MultiSlot._validateType (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.MultiSlot.adjust (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.MultiSlot.capacity (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.MultiSlot.clear (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.MultiSlot.diff (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.MultiSlot.discard (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.MultiSlot.getComponent (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.MultiSlot.getItemCD (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.MultiSlot.getRegions (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.MultiSlot.getSlotData (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.MultiSlot.getTypes (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.MultiSlot.isEmpty (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.MultiSlot.isEqual (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.MultiSlot.isLocked (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.MultiSlot.items (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.MultiSlot.lock (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.MultiSlot.remove (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.MultiSlot.set (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.MultiSlot.values (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_outfit.outfit.OutfitContainer — DECLARES_METHOD → vehicle_outfit.outfit.OutfitContainer.adjust (Runtime class dictionary)
- vehicle_outfit.outfit.OutfitContainer — DECLARES_METHOD → vehicle_outfit.outfit.OutfitContainer.clear (Runtime class dictionary)
- vehicle_outfit.outfit.OutfitContainer — DECLARES_METHOD → vehicle_outfit.outfit.OutfitContainer.diff (Runtime class dictionary)
- vehicle_outfit.outfit.OutfitContainer — DECLARES_METHOD → vehicle_outfit.outfit.OutfitContainer.discard (Runtime class dictionary)
- vehicle_outfit.outfit.OutfitContainer — DECLARES_METHOD → vehicle_outfit.outfit.OutfitContainer.getAreaID (Runtime class dictionary)
- vehicle_outfit.outfit.OutfitContainer — DECLARES_METHOD → vehicle_outfit.outfit.OutfitContainer.invalidate (Runtime class dictionary)
- vehicle_outfit.outfit.OutfitContainer — DECLARES_METHOD → vehicle_outfit.outfit.OutfitContainer.pack (Runtime class dictionary)
- vehicle_outfit.outfit.OutfitContainer — DECLARES_METHOD → vehicle_outfit.outfit.OutfitContainer.removePreview (Runtime class dictionary)
- vehicle_outfit.outfit.OutfitContainer — DECLARES_METHOD → vehicle_outfit.outfit.OutfitContainer.setSlotFor (Runtime class dictionary)
- vehicle_outfit.outfit.OutfitContainer — DECLARES_METHOD → vehicle_outfit.outfit.OutfitContainer.slotFor (Runtime class dictionary)
- vehicle_outfit.outfit.OutfitContainer — DECLARES_METHOD → vehicle_outfit.outfit.OutfitContainer.slots (Runtime class dictionary)
- vehicle_outfit.outfit.OutfitContainer — DECLARES_METHOD → vehicle_outfit.outfit.OutfitContainer.unpack (Runtime class dictionary)
- vehicle_outfit.outfit.OutfitContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_outfit.outfit.Outfit — DECLARES_METHOD → vehicle_outfit.outfit.Outfit._Outfit__getTypeRegions (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit — DECLARES_METHOD → vehicle_outfit.outfit.Outfit._construct (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit — DECLARES_METHOD → vehicle_outfit.outfit.Outfit._validateVehicle (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit — DECLARES_METHOD → vehicle_outfit.outfit.Outfit.adjust (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit — DECLARES_METHOD → vehicle_outfit.outfit.Outfit.clear (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit — DECLARES_METHOD → vehicle_outfit.outfit.Outfit.containers (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit — DECLARES_METHOD → vehicle_outfit.outfit.Outfit.copy (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit — DECLARES_METHOD → vehicle_outfit.outfit.Outfit.customizationDisplayType (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit — DECLARES_METHOD → vehicle_outfit.outfit.Outfit.diff (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit — DECLARES_METHOD → vehicle_outfit.outfit.Outfit.discard (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit — DECLARES_METHOD → vehicle_outfit.outfit.Outfit.getContainer (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit — DECLARES_METHOD → vehicle_outfit.outfit.Outfit.has (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit — DECLARES_METHOD → vehicle_outfit.outfit.Outfit.invalidate (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit — DECLARES_METHOD → vehicle_outfit.outfit.Outfit.invalidateItemsCounter (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit — DECLARES_METHOD → vehicle_outfit.outfit.Outfit.isEmpty (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit — DECLARES_METHOD → vehicle_outfit.outfit.Outfit.isEqual (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit — DECLARES_METHOD → vehicle_outfit.outfit.Outfit.items (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit — DECLARES_METHOD → vehicle_outfit.outfit.Outfit.itemsFull (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit — DECLARES_METHOD → vehicle_outfit.outfit.Outfit.pack (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit — DECLARES_METHOD → vehicle_outfit.outfit.Outfit.patch (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit — DECLARES_METHOD → vehicle_outfit.outfit.Outfit.removePreview (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit — DECLARES_METHOD → vehicle_outfit.outfit.Outfit.removeStyle (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit — DECLARES_METHOD → vehicle_outfit.outfit.Outfit.setContainer (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit — DECLARES_METHOD → vehicle_outfit.outfit.Outfit.setProgressionLevel (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit — DECLARES_METHOD → vehicle_outfit.outfit.Outfit.setSerialNumber (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit — DECLARES_METHOD → vehicle_outfit.outfit.Outfit.slots (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit — DECLARES_METHOD → vehicle_outfit.outfit.Outfit.slotsData (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit — DECLARES_PROPERTY → vehicle_outfit.outfit.Outfit.chassis (Runtime property descriptor)
- vehicle_outfit.outfit.Outfit — DECLARES_PROPERTY → vehicle_outfit.outfit.Outfit.gun (Runtime property descriptor)
- vehicle_outfit.outfit.Outfit — DECLARES_PROPERTY → vehicle_outfit.outfit.Outfit.hull (Runtime property descriptor)
- vehicle_outfit.outfit.Outfit — DECLARES_PROPERTY → vehicle_outfit.outfit.Outfit.id (Runtime property descriptor)
- vehicle_outfit.outfit.Outfit — DECLARES_PROPERTY → vehicle_outfit.outfit.Outfit.itemsCounter (Runtime property descriptor)
- vehicle_outfit.outfit.Outfit — DECLARES_PROPERTY → vehicle_outfit.outfit.Outfit.misc (Runtime property descriptor)
- vehicle_outfit.outfit.Outfit — DECLARES_PROPERTY → vehicle_outfit.outfit.Outfit.modelsSet (Runtime property descriptor)
- vehicle_outfit.outfit.Outfit — DECLARES_PROPERTY → vehicle_outfit.outfit.Outfit.originalCustomizationDisplayType (Runtime property descriptor)
- vehicle_outfit.outfit.Outfit — DECLARES_PROPERTY → vehicle_outfit.outfit.Outfit.progressionLevel (Runtime property descriptor)
- vehicle_outfit.outfit.Outfit — DECLARES_PROPERTY → vehicle_outfit.outfit.Outfit.serialNumber (Runtime property descriptor)
- vehicle_outfit.outfit.Outfit — DECLARES_PROPERTY → vehicle_outfit.outfit.Outfit.style (Runtime property descriptor)
- vehicle_outfit.outfit.Outfit — DECLARES_PROPERTY → vehicle_outfit.outfit.Outfit.turret (Runtime property descriptor)
- vehicle_outfit.outfit.Outfit — DECLARES_PROPERTY → vehicle_outfit.outfit.Outfit.vehicleCD (Runtime property descriptor)
- vehicle_outfit.outfit.Outfit — INHERITS → gui.shared.gui_items.gui_item.HasStrCD (Runtime class __bases__)
- vehicle_outfit.outfit.ProjectionDecalsMultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.ProjectionDecalsMultiSlot._cloneEmpty (Runtime class dictionary)
- vehicle_outfit.outfit.ProjectionDecalsMultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.ProjectionDecalsMultiSlot.add (Runtime class dictionary)
- vehicle_outfit.outfit.ProjectionDecalsMultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.ProjectionDecalsMultiSlot.adjust (Runtime class dictionary)
- vehicle_outfit.outfit.ProjectionDecalsMultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.ProjectionDecalsMultiSlot.clear (Runtime class dictionary)
- vehicle_outfit.outfit.ProjectionDecalsMultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.ProjectionDecalsMultiSlot.diff (Runtime class dictionary)
- vehicle_outfit.outfit.ProjectionDecalsMultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.ProjectionDecalsMultiSlot.discard (Runtime class dictionary)
- vehicle_outfit.outfit.ProjectionDecalsMultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.ProjectionDecalsMultiSlot.order (Runtime class dictionary)
- vehicle_outfit.outfit.ProjectionDecalsMultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.ProjectionDecalsMultiSlot.remove (Runtime class dictionary)
- vehicle_outfit.outfit.ProjectionDecalsMultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.ProjectionDecalsMultiSlot.reorder (Runtime class dictionary)
- vehicle_outfit.outfit.ProjectionDecalsMultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.ProjectionDecalsMultiSlot.set (Runtime class dictionary)
- vehicle_outfit.outfit.ProjectionDecalsMultiSlot — DECLARES_METHOD → vehicle_outfit.outfit.ProjectionDecalsMultiSlot.sortByTags (Runtime class dictionary)
- vehicle_outfit.outfit.ProjectionDecalsMultiSlot — INHERITS → vehicle_outfit.containers.MultiSlot (Runtime class __bases__)
- vehicle_outfit.outfit.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- vehicle_outfit.outfit.TankPartIndexes — DECLARES_METHOD → vehicle_outfit.outfit.TankPartIndexes.getName (Runtime class dictionary)
- vehicle_outfit.outfit.TankPartIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_outfit.outfit — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:14Z | runtime_introspection | Read-only REPL inventory: 140 symbols and 129 relationships.
