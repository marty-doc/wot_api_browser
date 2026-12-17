# items.components.c11n_constants runtime API

- Module: items.components.c11n_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:56Z
- Symbols: 58
- Resources: 0

## Runtime symbols

### items.components.c11n_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 71, 
  "attribute_names": [
    "ApplyArea", 
    "AttachmentLogic", 
    "AttachmentSize", 
    "AttachmentTags", 
    "AttachmentType", 
    "C11N_GUN_APPLY_REGIONS", 
    "C11N_GUN_REGION", 
    "C11N_MASK_REGION", 
    "C11N_MAX_REGION_NUM", 
    "CUSTOMIZATION_SLOTS_VEHICLE_PARTS", 
    "CamouflageTilingType", 
    "CamouflageTilingTypeNameToType", 
    "CamouflageTilingTypeNames", 
    "CustomizationDisplayType", 
    "CustomizationNamesToTypes", 
    "CustomizationType", 
    "CustomizationTypeNames", 
    "DEFAULT_DECAL_ANCHOR_SHIFT", 
    "DEFAULT_DECAL_CLIP_ANGLE", 
    "DEFAULT_DECAL_SCALE_FACTORS", 
    "DEFAULT_DECAL_TINT_COLOR", 
    "DEFAULT_GLOSS", 
    "DEFAULT_METALLIC", 
    "DEFAULT_PALETTE", 
    "DEFAULT_POSITION", 
    "DEFAULT_ROTATION", 
    "DEFAULT_SCALE", 
    "DEFAULT_SCALE_FACTOR_ID", 
    "DecalType", 
    "DecalTypeNames", 
    "EASING_TRANSITION_DURATION", 
    "EDITING_STYLE_REASONS", 
    "EMPTY_ITEM_ID", 
    "HANGER_POSTFIX", 
    "HIDDEN_CAMOUFLAGE_ID", 
    "IMMEDIATE_TRANSITION_DURATION", 
    "ImageOptions", 
    "ItemTags", 
    "MAX_ATTACHMENTS", 
    "MAX_CAMOUFLAGE_PATTERN_SIZE", 
    "MAX_ITEMS_FOR_BUY_OPERATION", 
    "MAX_OUTFIT_LENGTH", 
    "MAX_PROJECTION_DECALS", 
    "MAX_PROJECTION_DECALS_PER_AREA", 
    "MAX_SEQUENCES", 
    "MAX_STAT_TRACKERS", 
    "MAX_USERS_PROJECTION_DECALS", 
    "ModificationType", 
    "NO_OUTFIT_DATA", 
    "Options", 
    "PROJECTION_DECALS_SCALE_ID_VALUES", 
    "ProjectionDecalDirectionTags", 
    "ProjectionDecalFormTags", 
    "ProjectionDecalMatchingTags", 
    "ProjectionDecalPreferredTags", 
    "ProjectionDecalType", 
    "RENT_DEFAULT_BATTLES", 
    "RENT_IS_ALMOST_OVER_VALUE", 
    "Rarity", 
    "SLOT_DEFAULT_ALLOWED_MODEL", 
    "SLOT_TYPE_NAMES", 
    "SeasonType", 
    "SeasonTypeNames", 
    "SoftException", 
    "StatTrackerStatistic", 
    "StyleFlags", 
    "TOTAL_COUNTER_TYPE_DESCR", 
    "UNBOUND_VEH_KEY", 
    "absolute_import", 
    "reduce", 
    "viewitems"
  ]
}

### items.components.c11n_constants.ApplyArea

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

### items.components.c11n_constants.ApplyArea.getAppliedCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_constants.ApplyArea", 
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

### items.components.c11n_constants.AttachmentLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "FLAGS", 
    "FLAG_ANIMATION", 
    "FLAG_PART", 
    "PREFAB", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_constants.AttachmentSize

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "LARGE", 
    "MEDIUM", 
    "SMALL", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_constants.AttachmentTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "ROTATABLE", 
    "SCALABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_constants.AttachmentType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "GUN", 
    "GUN_LEFT", 
    "GUN_MANTLET", 
    "GUN_RIGHT", 
    "GUN_SLOTS", 
    "GUN_STATIC", 
    "TURRET", 
    "UNIVERSAL", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_constants.C11N_GUN_REGION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.c11n_constants.C11N_MASK_REGION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.c11n_constants.C11N_MAX_REGION_NUM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.c11n_constants.CamouflageTilingType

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

### items.components.c11n_constants.CustomizationDisplayType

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

### items.components.c11n_constants.CustomizationType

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

### items.components.c11n_constants.DEFAULT_DECAL_ANCHOR_SHIFT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.components.c11n_constants.DEFAULT_DECAL_CLIP_ANGLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.components.c11n_constants.DEFAULT_GLOSS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.components.c11n_constants.DEFAULT_METALLIC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.components.c11n_constants.DEFAULT_PALETTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.c11n_constants.DEFAULT_SCALE_FACTOR_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.c11n_constants.DecalType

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

### items.components.c11n_constants.EASING_TRANSITION_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.components.c11n_constants.EDITING_STYLE_REASONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED", 
    "IS_EDITABLE", 
    "NOT_EDITABLE", 
    "NOT_HAVE_ANY_PROGRESSIVE_DECALS", 
    "NOT_REACHED_LEVEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_constants.EMPTY_ITEM_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.c11n_constants.HANGER_POSTFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.components.c11n_constants.HIDDEN_CAMOUFLAGE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.c11n_constants.IMMEDIATE_TRANSITION_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.components.c11n_constants.ImageOptions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FULL_RGB", 
    "NONE"
  ], 
  "bases": []
}

### items.components.c11n_constants.ItemTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ADD_NATIONAL_EMBLEM", 
    "BATTLE_EFFECT", 
    "DIM", 
    "DISABLE_VERTICAL_MIRROR", 
    "FULL_RGB", 
    "HIDDEN_IN_UI", 
    "HIDE_IF_INCOMPATIBLE", 
    "IGR", 
    "IS_3D", 
    "LOCKED_ON_VEHICLE", 
    "NATIONAL_EMBLEM", 
    "ONLY_VERTICAL_MIRROR", 
    "PREMIUM_IGR", 
    "PROGRESSION_REQUIRED", 
    "PROGRESSION_REWIND_ENABLED", 
    "QUESTS_PROGRESSION", 
    "RARE", 
    "SHOW_DISABLED", 
    "STYLE_ONLY", 
    "STYLE_PROGRESSION", 
    "STYLE_SERIAL_NUMBER", 
    "VEHICLE_BOUND"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_constants.MAX_ATTACHMENTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.c11n_constants.MAX_CAMOUFLAGE_PATTERN_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.c11n_constants.MAX_ITEMS_FOR_BUY_OPERATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.c11n_constants.MAX_OUTFIT_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.c11n_constants.MAX_PROJECTION_DECALS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.c11n_constants.MAX_PROJECTION_DECALS_PER_AREA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.c11n_constants.MAX_SEQUENCES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.c11n_constants.MAX_STAT_TRACKERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.c11n_constants.MAX_USERS_PROJECTION_DECALS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.c11n_constants.ModificationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CAMOUFLAGE_AGE", 
    "GLOSS", 
    "METALLIC", 
    "PAINT_AGE", 
    "PAINT_FADING", 
    "UNDEFINED", 
    "USE_NEW_WEAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_constants.Options

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### items.components.c11n_constants.ProjectionDecalDirectionTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "ANY", 
    "FRONT", 
    "LEFT", 
    "LEFT_TO_RIGHT", 
    "PREFIX", 
    "RIGHT", 
    "RIGHT_TO_LEFT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_constants.ProjectionDecalFormTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "PREFIX", 
    "RECT1X2", 
    "RECT1X3", 
    "RECT1X4", 
    "RECT1X6", 
    "SQUARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_constants.ProjectionDecalMatchingTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### items.components.c11n_constants.ProjectionDecalPreferredTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "PREFIX", 
    "RECT1X2", 
    "RECT1X3", 
    "RECT1X4", 
    "RECT1X6", 
    "SQUARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_constants.ProjectionDecalType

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

### items.components.c11n_constants.RENT_DEFAULT_BATTLES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.c11n_constants.RENT_IS_ALMOST_OVER_VALUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.c11n_constants.Rarity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "EPIC", 
    "FILTERABLE", 
    "LEGENDARY", 
    "RARE", 
    "UI_EFFECT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_constants.SLOT_DEFAULT_ALLOWED_MODEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.components.c11n_constants.SLOT_TYPE_NAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "DECALS", 
    "EDITABLE_STYLE_DELETABLE", 
    "EFFECT", 
    "EMBLEM", 
    "FIXED", 
    "FIXED_EMBLEM", 
    "FIXED_INSCRIPTION", 
    "FIXED_PROJECTION_DECAL", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "PAINT", 
    "PROJECTION_DECAL", 
    "STAT_TRACKER", 
    "STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_constants.SeasonType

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

### items.components.c11n_constants.SeasonType.fromArenaKind

- Kind: method
- Signature: (arenaKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_constants.SeasonType", 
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

### items.components.c11n_constants.SoftException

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

### items.components.c11n_constants.StatTrackerStatistic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ALL", 
    "KILLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_constants.StyleFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ACTIVE", 
    "EMPTY", 
    "ENABLED", 
    "INSTALLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_constants.TOTAL_COUNTER_TYPE_DESCR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.c11n_constants.UNBOUND_VEH_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.c11n_constants.reduce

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

### items.components.c11n_constants.viewitems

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- items.components.c11n_constants.ApplyArea — DECLARES_METHOD → items.components.c11n_constants.ApplyArea.getAppliedCount (Runtime class dictionary)
- items.components.c11n_constants.ApplyArea — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.AttachmentLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.AttachmentSize — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.AttachmentTags — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.AttachmentType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.CamouflageTilingType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.CustomizationDisplayType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.CustomizationType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.DecalType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.EDITING_STYLE_REASONS — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.ItemTags — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.ModificationType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.ProjectionDecalDirectionTags — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.ProjectionDecalFormTags — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.ProjectionDecalMatchingTags — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.ProjectionDecalPreferredTags — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.ProjectionDecalType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.Rarity — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.SLOT_TYPE_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.SeasonType — DECLARES_METHOD → items.components.c11n_constants.SeasonType.fromArenaKind (Runtime class dictionary)
- items.components.c11n_constants.SeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- items.components.c11n_constants.StatTrackerStatistic — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_constants.StyleFlags — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:56Z | runtime_introspection | Read-only REPL inventory: 58 symbols and 25 relationships.
