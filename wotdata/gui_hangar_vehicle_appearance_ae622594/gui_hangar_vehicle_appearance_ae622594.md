# gui.hangar_vehicle_appearance runtime API

- Module: gui.hangar_vehicle_appearance
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:49Z
- Symbols: 395
- Resources: 0

## Runtime symbols

### gui.hangar_vehicle_appearance

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    "ANCHOR_TYPE_TO_SLOT_TYPE_MAP", 
    "ATTACHMENT_TYPE_TO_SLOT", 
    "ActivateContext", 
    "AnchorHelper", 
    "AnchorId", 
    "AnchorLocation", 
    "AnchorParams", 
    "ApplyArea", 
    "Area", 
    "AttachmentType", 
    "BaseCustomizationSlot", 
    "BigWorld", 
    "CACHE_SYNC_REASON", 
    "CGF", 
    "CameraMovementStates", 
    "CameraRelatedEvents", 
    "ColliderTypes", 
    "EASING_TRANSITION_DURATION", 
    "EVENT_BUS_SCOPE", 
    "EmblemSlot", 
    "Event", 
    "GUI_ITEM_TYPE", 
    "GenericComponents", 
    "HangarCameraSystem", 
    "HangarVehicleAppearance", 
    "ICustomizationService", 
    "IGuiItemsFactory", 
    "IItemsCache", 
    "ISettingsCore", 
    "ITurretAndGunAngles", 
    "List", 
    "MARK_ON_GUN_RECORD", 
    "Math", 
    "ModelsSetParams", 
    "PrefabLoader", 
    "PrefabsMapItem", 
    "SLOT_ASPECT_RATIO", 
    "SLOT_TYPES", 
    "SLOT_TYPE_TO_ANCHOR_TYPE_MAP", 
    "SimpleTurretRotator", 
    "TYPE_CHECKING", 
    "TankNodeNames", 
    "TankPartIndexes", 
    "TankPartNames", 
    "VehicleAppearanceComponent", 
    "VehiclePartsTuple", 
    "VehicleShadowManager", 
    "VehicleStickers", 
    "Vehicular", 
    "_CAMERA_CAPSULE_GUN_SCALE", 
    "_CAMERA_CAPSULE_SCALE", 
    "_CAMERA_MIN_DIST_FACTOR", 
    "_HANGAR_TURRET_SHIFT", 
    "_LoadStateNotifier", 
    "_PROJECTION_DECAL_OVERLAPPING_FACTOR", 
    "_SHOULD_CHECK_DECAL_UNDER_GUN", 
    "_logger", 
    "absolute_import", 
    "camouflages", 
    "createVehicleComposition", 
    "dependency", 
    "division", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_eventBus", 
    "g_tankActiveCamouflage", 
    "getExtraSlotMap", 
    "getObjectSlots", 
    "getProgectionDecalAspect", 
    "hangarCFG", 
    "hasTurretRotator", 
    "logging", 
    "makeCallbackWeak", 
    "math", 
    "math_utils", 
    "namedtuple", 
    "nextTick", 
    "partial", 
    "removeComposition", 
    "typing", 
    "viewitems", 
    "viewvalues", 
    "weakref"
  ]
}

### gui.hangar_vehicle_appearance.ActivateContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ActivateContext(collisions, generalWheelsAnimator, dirtComponent)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "collisions", 
    "dirtComponent", 
    "generalWheelsAnimator"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.hangar_vehicle_appearance.ActivateContext._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ActivateContext", 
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

### gui.hangar_vehicle_appearance.ActivateContext._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ActivateContext object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ActivateContext", 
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

### gui.hangar_vehicle_appearance.ActivateContext._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ActivateContext object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ActivateContext", 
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

### gui.hangar_vehicle_appearance.ActivateContext.collisions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.ActivateContext"
}

### gui.hangar_vehicle_appearance.ActivateContext.dirtComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.ActivateContext"
}

### gui.hangar_vehicle_appearance.ActivateContext.generalWheelsAnimator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.ActivateContext"
}

### gui.hangar_vehicle_appearance.AnchorHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

AnchorHelper(location, descriptor, turretYaw, partIdx, attachedPartIdx)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "attachedPartIdx", 
    "descriptor", 
    "location", 
    "partIdx", 
    "turretYaw"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.hangar_vehicle_appearance.AnchorHelper._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.AnchorHelper", 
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

### gui.hangar_vehicle_appearance.AnchorHelper._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new AnchorHelper object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.AnchorHelper", 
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

### gui.hangar_vehicle_appearance.AnchorHelper._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new AnchorHelper object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.AnchorHelper", 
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

### gui.hangar_vehicle_appearance.AnchorHelper.attachedPartIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.AnchorHelper"
}

### gui.hangar_vehicle_appearance.AnchorHelper.descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.AnchorHelper"
}

### gui.hangar_vehicle_appearance.AnchorHelper.location

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.AnchorHelper"
}

### gui.hangar_vehicle_appearance.AnchorHelper.partIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.AnchorHelper"
}

### gui.hangar_vehicle_appearance.AnchorHelper.turretYaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.AnchorHelper"
}

### gui.hangar_vehicle_appearance.AnchorId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

AnchorId(slotType, areaId, regionIdx)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "areaId", 
    "regionIdx", 
    "slotType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.hangar_vehicle_appearance.AnchorId._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.AnchorId", 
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

### gui.hangar_vehicle_appearance.AnchorId._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new AnchorId object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.AnchorId", 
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

### gui.hangar_vehicle_appearance.AnchorId._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new AnchorId object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.AnchorId", 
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

### gui.hangar_vehicle_appearance.AnchorId.areaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.AnchorId"
}

### gui.hangar_vehicle_appearance.AnchorId.regionIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.AnchorId"
}

### gui.hangar_vehicle_appearance.AnchorId.slotType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.AnchorId"
}

### gui.hangar_vehicle_appearance.AnchorLocation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

AnchorLocation(position, normal, up)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "normal", 
    "position", 
    "up"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.hangar_vehicle_appearance.AnchorLocation._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.AnchorLocation", 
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

### gui.hangar_vehicle_appearance.AnchorLocation._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new AnchorLocation object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.AnchorLocation", 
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

### gui.hangar_vehicle_appearance.AnchorLocation._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new AnchorLocation object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.AnchorLocation", 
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

### gui.hangar_vehicle_appearance.AnchorLocation.normal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.AnchorLocation"
}

### gui.hangar_vehicle_appearance.AnchorLocation.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.AnchorLocation"
}

### gui.hangar_vehicle_appearance.AnchorLocation.up

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.AnchorLocation"
}

### gui.hangar_vehicle_appearance.AnchorParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

AnchorParams(location, descriptor, id)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "descriptor", 
    "id", 
    "location"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.hangar_vehicle_appearance.AnchorParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.AnchorParams", 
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

### gui.hangar_vehicle_appearance.AnchorParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new AnchorParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.AnchorParams", 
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

### gui.hangar_vehicle_appearance.AnchorParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new AnchorParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.AnchorParams", 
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

### gui.hangar_vehicle_appearance.AnchorParams.descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.AnchorParams"
}

### gui.hangar_vehicle_appearance.AnchorParams.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.AnchorParams"
}

### gui.hangar_vehicle_appearance.AnchorParams.location

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.AnchorParams"
}

### gui.hangar_vehicle_appearance.ApplyArea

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

### gui.hangar_vehicle_appearance.ApplyArea.getAppliedCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ApplyArea", 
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

### gui.hangar_vehicle_appearance.Area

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

### gui.hangar_vehicle_appearance.AttachmentType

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

### gui.hangar_vehicle_appearance.BaseCustomizationSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "anchorDirection", 
    "anchorPosition", 
    "areaId", 
    "descriptor", 
    "regionIdx", 
    "slotId"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.slots.BaseSlot"
  ]
}

### gui.hangar_vehicle_appearance.BaseCustomizationSlot.anchorDirection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.BaseCustomizationSlot"
}

### gui.hangar_vehicle_appearance.BaseCustomizationSlot.anchorPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.BaseCustomizationSlot"
}

### gui.hangar_vehicle_appearance.BaseCustomizationSlot.areaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.BaseCustomizationSlot"
}

### gui.hangar_vehicle_appearance.BaseCustomizationSlot.descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.BaseCustomizationSlot"
}

### gui.hangar_vehicle_appearance.BaseCustomizationSlot.regionIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.BaseCustomizationSlot"
}

### gui.hangar_vehicle_appearance.BaseCustomizationSlot.slotId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.BaseCustomizationSlot"
}

### gui.hangar_vehicle_appearance.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_vehicle_appearance.CameraMovementStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FROM_OBJECT", 
    "MOVING_TO_OBJECT", 
    "ON_OBJECT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_vehicle_appearance.CameraRelatedEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CAMERA_ENTITY_UPDATED", 
    "FORCE_DISABLE_CAMERA_MOVEMENT", 
    "FORCE_DISABLE_IDLE_PARALAX_MOVEMENT", 
    "IDLE_CAMERA", 
    "LOBBY_VIEW_MOUSE_MOVE", 
    "ON_RESIZE", 
    "VEHICLE_LOADING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.hangar_vehicle_appearance.ColliderTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DYNAMIC_COLLIDER", 
    "DYNAMIC_FLAG", 
    "HANGAR_FLAG", 
    "HANGAR_PLAYER_VEHICLE_COLLIDER", 
    "HANGAR_VEHICLE_COLLIDER", 
    "PLATOON_VEHICLE_COLLIDER", 
    "PLAYER_FLAG", 
    "PLAYER_VEHICLE_COLLIDER", 
    "TANK_FLAG", 
    "VEHICLE_COLLIDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_vehicle_appearance.EASING_TRANSITION_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.hangar_vehicle_appearance.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_vehicle_appearance.EmblemSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "applyToFabric", 
    "emblemId", 
    "hideIfDamaged", 
    "isMirrored", 
    "isUVProportional", 
    "rayEnd", 
    "rayStart", 
    "rayUp", 
    "size", 
    "slotId"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.slots.BaseSlot"
  ]
}

### gui.hangar_vehicle_appearance.EmblemSlot.applyToFabric

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.EmblemSlot"
}

### gui.hangar_vehicle_appearance.EmblemSlot.emblemId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.EmblemSlot"
}

### gui.hangar_vehicle_appearance.EmblemSlot.hideIfDamaged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.EmblemSlot"
}

### gui.hangar_vehicle_appearance.EmblemSlot.isMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.EmblemSlot"
}

### gui.hangar_vehicle_appearance.EmblemSlot.isUVProportional

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.EmblemSlot"
}

### gui.hangar_vehicle_appearance.EmblemSlot.rayEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.EmblemSlot"
}

### gui.hangar_vehicle_appearance.EmblemSlot.rayStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.EmblemSlot"
}

### gui.hangar_vehicle_appearance.EmblemSlot.rayUp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.EmblemSlot"
}

### gui.hangar_vehicle_appearance.EmblemSlot.size

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.EmblemSlot"
}

### gui.hangar_vehicle_appearance.EmblemSlot.slotId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.EmblemSlot"
}

### gui.hangar_vehicle_appearance.GUI_ITEM_TYPE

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

### gui.hangar_vehicle_appearance.HangarCameraSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "ActiveCameraAccess", 
    "ActiveCameraIterate", 
    "CameraAccess", 
    "CameraActivated", 
    "CameraFlightAccess", 
    "CameraIterate", 
    "DofAccess", 
    "FlyByAccess", 
    "FovAccess", 
    "IdleAccess", 
    "OrbitAccess", 
    "OrbitActivated", 
    "OrbitIterate", 
    "ParallaxAccess", 
    "Reactions", 
    "ShiftAccess", 
    "TransformAccess", 
    "VehicleToCameraAlignmentAccess", 
    "_HangarCameraSystem__activateDOF", 
    "_HangarCameraSystem__calculateDynamicFov", 
    "_HangarCameraSystem__deactivateCameraComponents", 
    "_HangarCameraSystem__handleLobbyViewMouseEvent", 
    "_HangarCameraSystem__interpolateDOF", 
    "_HangarCameraSystem__interpolateFOV", 
    "_HangarCameraSystem__normaliseAngle", 
    "_HangarCameraSystem__onCameraSwitched", 
    "_HangarCameraSystem__onFlybyFinished", 
    "_HangarCameraSystem__onSetFovSetting", 
    "_HangarCameraSystem__setCameraShift", 
    "_HangarCameraSystem__setupCamera", 
    "_HangarCameraSystem__setupFlightParams", 
    "_HangarCameraSystem__startFlight", 
    "_HangarCameraSystem__switchByCameraName", 
    "_hangarSpace", 
    "_settingsCore", 
    "activateCamera", 
    "activateCameraFlyby", 
    "cameraExists", 
    "deactivateCameraFlyby", 
    "enableMovementByMouse", 
    "enablePlatoonMode", 
    "findCameraGameObjectByName", 
    "getCameraFlyBy", 
    "getCurrentCameraName", 
    "isCameraAdded", 
    "isCameraSwitching", 
    "moveCamera", 
    "onCameraAdded", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onOrbitCameraActivated", 
    "resetCameraTarget", 
    "setDOFParams", 
    "setMinDist", 
    "switchByCameraName", 
    "switchToTank", 
    "tick", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__activateDOF

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__interpolateDOF

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 824, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__interpolateFOV

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__normaliseAngle

- Kind: method
- Signature: (self, angle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "angle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__onCameraSwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__onFlybyFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__onSetFovSetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__setCameraShift

- Kind: method
- Signature: (self, shiftComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shiftComponent"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__setupCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameObject", 
      "resetTransform", 
      "forceUpdate"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__setupFlightParams

- Kind: method
- Signature: (self, gameObject, prevCameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameObject", 
      "prevCameraName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__startFlight

- Kind: method
- Signature: (self, prevMatrix, targetMatrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevMatrix", 
      "targetMatrix"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__switchByCameraName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "name", 
      "instantly", 
      "resetTransform", 
      "forceUpdate"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem.activateCamera

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem.activateCameraFlyby

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem.cameraExists

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem.deactivateCameraFlyby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem.enableMovementByMouse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enableRotation", 
      "enableZoom"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem.enablePlatoonMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem.findCameraGameObjectByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem.getCameraFlyBy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem.getCurrentCameraName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem.isCameraAdded

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem.isCameraSwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem.moveCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "targetPos", 
      "yaw", 
      "pitch", 
      "distance", 
      "duration", 
      "distConstraints"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "0", 
      ""
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem.onCameraAdded

- Kind: method
- Signature: (self, cameraComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraComponent"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem.onOrbitCameraActivated

- Kind: method
- Signature: (self, cameraComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraComponent"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem.resetCameraTarget

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "duration", 
      "resetRotation", 
      "resetDistance"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem.setDOFParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enabled", 
      "dofParams"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem.setMinDist

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem.switchByCameraName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "name", 
      "instantly", 
      "resetTransform", 
      "forceUpdate"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem.switchToTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "instantly", 
      "resetTransform"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarCameraSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 98, 
  "attribute_names": [
    "_HangarVehicleAppearance__ROOT_NODE_NAME", 
    "_HangarVehicleAppearance__applyAttachmentsVisibility", 
    "_HangarVehicleAppearance__applyCustomization", 
    "_HangarVehicleAppearance__applyToAnchorLocation", 
    "_HangarVehicleAppearance__assembleModel", 
    "_HangarVehicleAppearance__clearCustomLogicComponents", 
    "_HangarVehicleAppearance__correctTurretYaw", 
    "_HangarVehicleAppearance__doFinalSetup", 
    "_HangarVehicleAppearance__fireResourcesLoadedEvent", 
    "_HangarVehicleAppearance__getAnchorHelper", 
    "_HangarVehicleAppearance__getAnchorHelperById", 
    "_HangarVehicleAppearance__getAttachedPartIdx", 
    "_HangarVehicleAppearance__getDecalCorners", 
    "_HangarVehicleAppearance__getEmblemAnchorHelper", 
    "_HangarVehicleAppearance__getGunNode", 
    "_HangarVehicleAppearance__getHullCentralPoint", 
    "_HangarVehicleAppearance__getStyleProgressionOutfitData", 
    "_HangarVehicleAppearance__getTurretYawForAnchor", 
    "_HangarVehicleAppearance__handleAttachmentsUpdated", 
    "_HangarVehicleAppearance__handleEntityUpdated", 
    "_HangarVehicleAppearance__initAnchorsHelpers", 
    "_HangarVehicleAppearance__initAnchorsParams", 
    "_HangarVehicleAppearance__onAnimatorsLoaded", 
    "_HangarVehicleAppearance__onAttachmentLoaded", 
    "_HangarVehicleAppearance__onClanDBIDRetrieved", 
    "_HangarVehicleAppearance__onItemsCacheSyncCompleted", 
    "_HangarVehicleAppearance__onResourcesLoaded", 
    "_HangarVehicleAppearance__onSettingsChanged", 
    "_HangarVehicleAppearance__onVehicleChanged", 
    "_HangarVehicleAppearance__reload", 
    "_HangarVehicleAppearance__reloadShadowManagerTarget", 
    "_HangarVehicleAppearance__setGunMatrix", 
    "_HangarVehicleAppearance__setupModel", 
    "_HangarVehicleAppearance__startBuild", 
    "_HangarVehicleAppearance__updateAnchorHelperWithId", 
    "_HangarVehicleAppearance__updateAnchorsParams", 
    "_HangarVehicleAppearance__updateCamouflage", 
    "_HangarVehicleAppearance__updateCustomLogicComponents", 
    "_HangarVehicleAppearance__updateDecals", 
    "_HangarVehicleAppearance__updatePaint", 
    "_HangarVehicleAppearance__updateProjectionDecals", 
    "_HangarVehicleAppearance__updateStyleProgression", 
    "_cameraPartsIdx", 
    "_connectCollider", 
    "_getActiveOutfit", 
    "_getColliderType", 
    "_getGunPitch", 
    "_getThisVehicleDossierInsigniaRank", 
    "_getTurretYaw", 
    "_initDirtComponent", 
    "_recreateLinks", 
    "_reloadColliderType", 
    "_requestClanDBIDForStickers", 
    "_reset", 
    "attachments", 
    "collisions", 
    "compoundModel", 
    "computeFullVehicleLength", 
    "computeVehicleHeight", 
    "computeVehicleLength", 
    "customizationService", 
    "destroy", 
    "fakeShadowDefinedInHullTexture", 
    "fashion", 
    "fashions", 
    "filter", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getGunPitch", 
    "getVehicleCentralPoint", 
    "id", 
    "isCompositionReady", 
    "isDestroyed", 
    "isLoaded", 
    "isReady", 
    "itemsCache", 
    "itemsFactory", 
    "loadState", 
    "modelsSetParams", 
    "onActivate", 
    "outfit", 
    "recreate", 
    "recreateRequired", 
    "refresh", 
    "remove", 
    "rotateGunForAngle", 
    "rotateGunToDefault", 
    "rotateTurretForAnchor", 
    "setCompositionReady", 
    "settingsCore", 
    "slotPrefabs", 
    "turretAndGunAngles", 
    "typeDescriptor", 
    "updateAnchorsParams", 
    "updateAttachments", 
    "updateCustomization", 
    "vehicleState", 
    "vehicleStickers"
  ], 
  "bases": [
    "cgf_client_common.prefab_loader.PrefabLoader"
  ]
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__applyAttachmentsVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__applyCustomization

- Kind: method
- Signature: (self, outfit, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "outfit", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1058, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__applyToAnchorLocation

- Kind: method
- Signature: (self, anchorLocation, transform)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "anchorLocation", 
      "transform"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__assembleModel

- Kind: method
- Signature: (self, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 732, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__clearCustomLogicComponents

- Kind: method
- Signature: (self, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__correctTurretYaw

- Kind: method
- Signature: (self, anchorHelper, defaultYaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "anchorHelper", 
      "defaultYaw"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__doFinalSetup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 969, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__fireResourcesLoadedEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelper

- Kind: method
- Signature: (self, anchor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "anchor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelperById

- Kind: method
- Signature: (self, anchorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "anchorId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getAttachedPartIdx

- Kind: method
- Signature: (self, position, normal, tankPartIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "position", 
      "normal", 
      "tankPartIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getDecalCorners

- Kind: method
- Signature: (self, position, direction, up, slotDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "position", 
      "direction", 
      "up", 
      "slotDescriptor"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getEmblemAnchorHelper

- Kind: method
- Signature: (self, anchor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "anchor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getGunNode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getHullCentralPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getStyleProgressionOutfitData

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getTurretYawForAnchor

- Kind: method
- Signature: (self, anchorId, defaultYaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "anchorId", 
      "defaultYaw"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__handleAttachmentsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__handleEntityUpdated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 934, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsHelpers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__onAnimatorsLoaded

- Kind: method
- Signature: (self, buildInd, outfit, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "buildInd", 
      "outfit", 
      "resourceRefs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__onAttachmentLoaded

- Kind: method
- Signature: (self, attachment, objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "attachment", 
      "objects", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__onClanDBIDRetrieved

- Kind: method
- Signature: (self, _, clanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "clanID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__onItemsCacheSyncCompleted

- Kind: method
- Signature: (self, updateReason, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updateReason", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 851, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__onResourcesLoaded

- Kind: method
- Signature: (self, buildInd, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "buildInd", 
      "resourceRefs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__reload

- Kind: method
- Signature: (self, vDesc, vState, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vDesc", 
      "vState", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__reloadShadowManagerTarget

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__setGunMatrix

- Kind: method
- Signature: (self, gunMatrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunMatrix"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__setupModel

- Kind: method
- Signature: (self, buildIdx, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "buildIdx", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__startBuild

- Kind: method
- Signature: (self, vDesc, vState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vDesc", 
      "vState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorHelperWithId

- Kind: method
- Signature: (self, anchorId, newAnchorHelper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "anchorId", 
      "newAnchorHelper"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorsParams

- Kind: method
- Signature: (self, tankPartsToUpdate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankPartsToUpdate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updateCamouflage

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updateCustomLogicComponents

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updateDecals

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updatePaint

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updateProjectionDecals

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updateStyleProgression

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._cameraPartsIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._connectCollider

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collisions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._getActiveOutfit

- Kind: method
- Signature: (self, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vDesc"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._getColliderType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 931, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._getGunPitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._getThisVehicleDossierInsigniaRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._getTurretYaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._initDirtComponent

- Kind: method
- Signature: (self, dirtComponent, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dirtComponent", 
      "collisions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._recreateLinks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._reloadColliderType

- Kind: method
- Signature: (self, state, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "collisions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 940, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._requestClanDBIDForStickers

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.attachments

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.collisions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.compoundModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.computeFullVehicleLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.computeVehicleHeight

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collisions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.computeVehicleLength

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collisions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.fakeShadowDefinedInHullTexture

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.fashion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.fashions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "areaId", 
      "regionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.getCentralPointForArea

- Kind: method
- Signature: (self, areaIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaIdx"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1027, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.getGunPitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.getVehicleCentralPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.isCompositionReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.isDestroyed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.isLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.loadState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.modelsSetParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.onActivate

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.outfit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.recreate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vDesc", 
      "vState", 
      "callback", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.recreateRequired

- Kind: method
- Signature: (self, newOutfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newOutfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.refresh

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "outfit", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.remove

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.rotateGunForAngle

- Kind: method
- Signature: (self, gunPitchAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunPitchAngle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.rotateGunToDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.rotateTurretForAnchor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "anchorId", 
      "duration"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0.8"
    ], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1095, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.setCompositionReady

- Kind: method
- Signature: (self, ready)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ready"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.slotPrefabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.typeDescriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.updateAnchorsParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankPartsToUpdate"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.updateAttachments

- Kind: method
- Signature: (self, prevAttachments)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prevAttachments"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.updateCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "outfit", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.vehicleState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.vehicleStickers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

### gui.hangar_vehicle_appearance.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_vehicle_appearance.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "season", 
      "modeId", 
      "tabId", 
      "source", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "areaId", 
      "slotId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

### gui.hangar_vehicle_appearance.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

### gui.hangar_vehicle_appearance.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "outfit", 
      "style", 
      "vehCD", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "callback", 
      "season", 
      "modeId", 
      "tabId", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.IGuiItemsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "clear", 
    "createAccountDossier", 
    "createBadge", 
    "createCustomization", 
    "createEquipment", 
    "createGuiItem", 
    "createGuiItemFromCompactDescr", 
    "createGuiItemsOfSameType", 
    "createLootBox", 
    "createModuleMechanicItem", 
    "createOptionalDevice", 
    "createOutfit", 
    "createShell", 
    "createTankman", 
    "createTankmanDossier", 
    "createVehPostProgression", 
    "createVehicle", 
    "createVehicleChassis", 
    "createVehicleDossier", 
    "createVehicleEngine", 
    "createVehicleFuelTank", 
    "createVehicleGun", 
    "createVehicleMechanicItem", 
    "createVehicleRadio", 
    "createVehicleTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_vehicle_appearance.IGuiItemsFactory.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.IGuiItemsFactory.createAccountDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossier", 
      "playerDBID", 
      "rated7x7Seasons"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.IGuiItemsFactory.createBadge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "descriptor", 
      "proxy", 
      "extraData", 
      "receivedBadges"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.IGuiItemsFactory.createCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.IGuiItemsFactory.createEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "isBoughtForCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.IGuiItemsFactory.createGuiItem

- Kind: method
- Signature: (self, itemTypeIdx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemTypeIdx"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.hangar_vehicle_appearance.IGuiItemsFactory.createGuiItemFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.hangar_vehicle_appearance.IGuiItemsFactory.createGuiItemsOfSameType

- Kind: method
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeIdx", 
      "compactDecrs", 
      "proxy"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.hangar_vehicle_appearance.IGuiItemsFactory.createLootBox

- Kind: method
- Signature: (self, lootBoxID, lootBoxConfig, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "lootBoxID", 
      "lootBoxConfig", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.IGuiItemsFactory.createModuleMechanicItem

- Kind: method
- Signature: (self, mechanic, itemType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "itemType"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.hangar_vehicle_appearance.IGuiItemsFactory.createOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.IGuiItemsFactory.createOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.IGuiItemsFactory.createShell

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "count", 
      "proxy", 
      "isBoughtForCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.IGuiItemsFactory.createTankman

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "inventoryID", 
      "vehicle", 
      "dismissedAt", 
      "proxy", 
      "vehicleSlotIdx", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1", 
      "", 
      "", 
      "", 
      "-1", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.IGuiItemsFactory.createTankmanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "tmanDescr", 
      "tankmanDossierDescr", 
      "extDossier", 
      "playerDBID", 
      "currentVehicleItem"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehPostProgression

- Kind: method
- Signature: (self, vehIntCD, state, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "state", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "inventoryID", 
      "typeCompDescr", 
      "proxy", 
      "extData", 
      "invData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "-1", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehicleChassis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehicleDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossier", 
      "vehTypeCompDescr", 
      "playerDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehicleEngine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehicleFuelTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehicleGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehicleMechanicItem

- Kind: method
- Signature: (self, mechanic, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehicleRadio

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehicleTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.hangar_vehicle_appearance.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.IItemsCache"
}

### gui.hangar_vehicle_appearance.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.IItemsCache"
}

### gui.hangar_vehicle_appearance.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.IItemsCache"
}

### gui.hangar_vehicle_appearance.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_vehicle_appearance.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore"
}

### gui.hangar_vehicle_appearance.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore"
}

### gui.hangar_vehicle_appearance.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore"
}

### gui.hangar_vehicle_appearance.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore"
}

### gui.hangar_vehicle_appearance.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore"
}

### gui.hangar_vehicle_appearance.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ITurretAndGunAngles

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "destroy", 
    "getGunPitch", 
    "getTurretYaw", 
    "init", 
    "reset", 
    "set"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_vehicle_appearance.ITurretAndGunAngles.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ITurretAndGunAngles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/turret_gun_angles.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ITurretAndGunAngles.getGunPitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ITurretAndGunAngles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/turret_gun_angles.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ITurretAndGunAngles.getTurretYaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ITurretAndGunAngles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/turret_gun_angles.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ITurretAndGunAngles.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ITurretAndGunAngles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/turret_gun_angles.py", 
    "first_line": 3, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ITurretAndGunAngles.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ITurretAndGunAngles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/turret_gun_angles.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.ITurretAndGunAngles.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ITurretAndGunAngles", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gunPitch", 
      "turretYaw"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0.0", 
      "0.0"
    ], 
    "filename": "scripts/client/skeletons/gui/turret_gun_angles.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.List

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
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### gui.hangar_vehicle_appearance.ModelsSetParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ModelsSetParams(skin, state, attachments)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "attachments", 
    "skin", 
    "state"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.hangar_vehicle_appearance.ModelsSetParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ModelsSetParams", 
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

### gui.hangar_vehicle_appearance.ModelsSetParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ModelsSetParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ModelsSetParams", 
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

### gui.hangar_vehicle_appearance.ModelsSetParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ModelsSetParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.ModelsSetParams", 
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

### gui.hangar_vehicle_appearance.ModelsSetParams.attachments

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.ModelsSetParams"
}

### gui.hangar_vehicle_appearance.ModelsSetParams.skin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.ModelsSetParams"
}

### gui.hangar_vehicle_appearance.ModelsSetParams.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.ModelsSetParams"
}

### gui.hangar_vehicle_appearance.PrefabLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_PrefabLoader__startPrefabLoad", 
    "_cancelPrefabLoadRequests", 
    "_clearLoadingQueue", 
    "_destroy", 
    "_flushLoadingQueue", 
    "isReady", 
    "loadPrefab"
  ], 
  "bases": [
    "cgf_client_common.game_object_holder.GameObjectHolder"
  ]
}

### gui.hangar_vehicle_appearance.PrefabLoader._PrefabLoader__startPrefabLoad

- Kind: method
- Signature: (self, prefab, go, vector, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.PrefabLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "prefab", 
      "go", 
      "vector", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/cgf_client_common/prefab_loader.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.PrefabLoader._cancelPrefabLoadRequests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.PrefabLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/cgf_client_common/prefab_loader.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.PrefabLoader._clearLoadingQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.PrefabLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/cgf_client_common/prefab_loader.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.PrefabLoader._destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.PrefabLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/cgf_client_common/prefab_loader.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.PrefabLoader._flushLoadingQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.PrefabLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/cgf_client_common/prefab_loader.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.PrefabLoader.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.PrefabLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/cgf_client_common/prefab_loader.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.PrefabLoader.loadPrefab

- Kind: method
- Signature: (self, prefab, go, vector, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.PrefabLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "prefab", 
      "go", 
      "vector", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/cgf_client_common/prefab_loader.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.PrefabsMapItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "path", 
    "slot"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### gui.hangar_vehicle_appearance.PrefabsMapItem.path

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.hangar_vehicle_appearance.PrefabsMapItem"
}

### gui.hangar_vehicle_appearance.PrefabsMapItem.slot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.hangar_vehicle_appearance.PrefabsMapItem"
}

### gui.hangar_vehicle_appearance.SimpleTurretRotator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_SimpleTurretRotator__ROTATION_TICK_LENGTH", 
    "_SimpleTurretRotator__easing", 
    "_SimpleTurretRotator__easingCls", 
    "_SimpleTurretRotator__isStarted", 
    "_SimpleTurretRotator__onTick", 
    "_SimpleTurretRotator__rotationTime", 
    "_SimpleTurretRotator__targetTurretYaw", 
    "_SimpleTurretRotator__timerID", 
    "_SimpleTurretRotator__turretMatrixAnimator", 
    "_SimpleTurretRotator__turretPitch", 
    "_SimpleTurretRotator__turretTranslation", 
    "_SimpleTurretRotator__turretYaw", 
    "_SimpleTurretRotator__updateTurretMatrix", 
    "_eventsManager", 
    "destroy", 
    "isStarted", 
    "onTurretRotated", 
    "onTurretRotationStarted", 
    "reset", 
    "setEasing", 
    "start", 
    "stop", 
    "turretMatrix", 
    "turretYaw"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_vehicle_appearance.SimpleTurretRotator._SimpleTurretRotator__onTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.SimpleTurretRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/simple_turret_rotator.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.SimpleTurretRotator._SimpleTurretRotator__updateTurretMatrix

- Kind: method
- Signature: (self, yaw, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.SimpleTurretRotator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "yaw", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/simple_turret_rotator.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.SimpleTurretRotator.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.SimpleTurretRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/simple_turret_rotator.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.SimpleTurretRotator.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.SimpleTurretRotator"
}

### gui.hangar_vehicle_appearance.SimpleTurretRotator.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.SimpleTurretRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/simple_turret_rotator.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.SimpleTurretRotator.setEasing

- Kind: method
- Signature: (self, easingCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.SimpleTurretRotator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "easingCls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/simple_turret_rotator.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.SimpleTurretRotator.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.SimpleTurretRotator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetTurretYaw", 
      "rotationTime"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/simple_turret_rotator.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.SimpleTurretRotator.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.SimpleTurretRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/simple_turret_rotator.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.SimpleTurretRotator.turretMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.SimpleTurretRotator"
}

### gui.hangar_vehicle_appearance.SimpleTurretRotator.turretYaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.SimpleTurretRotator"
}

### gui.hangar_vehicle_appearance.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.hangar_vehicle_appearance.TankNodeNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "CHASSIS_MID_TRAIL", 
    "GUI", 
    "GUN_FIRE", 
    "GUN_INCLINATION", 
    "GUN_JOINT", 
    "GUN_RECOIL", 
    "GUN_RECOIL_L", 
    "GUN_RECOIL_R", 
    "HULL_FIRE_1", 
    "HULL_SWINGING", 
    "TRACK_LEFT_FRONT", 
    "TRACK_LEFT_MID", 
    "TRACK_LEFT_REAR", 
    "TRACK_LEFT_UP_FRONT", 
    "TRACK_LEFT_UP_REAR", 
    "TRACK_RIGHT_FRONT", 
    "TRACK_RIGHT_MID", 
    "TRACK_RIGHT_REAR", 
    "TRACK_RIGHT_UP_FRONT", 
    "TRACK_RIGHT_UP_REAR", 
    "TURRET_JOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_vehicle_appearance.TankPartIndexes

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

### gui.hangar_vehicle_appearance.TankPartIndexes.getName

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.TankPartIndexes", 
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

### gui.hangar_vehicle_appearance.TankPartNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_vehicle_appearance.TankPartNames.getActualNodeNameByPartName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.TankPartNames", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "partName", 
      "isAlive"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.TankPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.TankPartNames", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.VehicleAppearanceComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "domain", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_vehicle_appearance.VehiclePartsTuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

VehiclePartsTuple(chassis, hull, turret, gun)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "chassis", 
    "gun", 
    "hull", 
    "turret"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.hangar_vehicle_appearance.VehiclePartsTuple._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.VehiclePartsTuple", 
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

### gui.hangar_vehicle_appearance.VehiclePartsTuple._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VehiclePartsTuple object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.VehiclePartsTuple", 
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

### gui.hangar_vehicle_appearance.VehiclePartsTuple._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VehiclePartsTuple object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.VehiclePartsTuple", 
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

### gui.hangar_vehicle_appearance.VehiclePartsTuple.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.VehiclePartsTuple"
}

### gui.hangar_vehicle_appearance.VehiclePartsTuple.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.VehiclePartsTuple"
}

### gui.hangar_vehicle_appearance.VehiclePartsTuple.hull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.VehiclePartsTuple"
}

### gui.hangar_vehicle_appearance.VehiclePartsTuple.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.VehiclePartsTuple"
}

### gui.hangar_vehicle_appearance.VehicleShadowManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "activate", 
    "changeCameraMode", 
    "changePlayerTarget", 
    "deactivate", 
    "domain", 
    "reattachCompoundModel", 
    "registerCompoundModel", 
    "unregisterCompoundModel", 
    "updatePlayerTarget", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_vehicle_appearance.VehicleShadowManager.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.VehicleShadowManager.changeCameraMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cameraMode", 
      "currentVehicleId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.VehicleShadowManager.changePlayerTarget

- Kind: method
- Signature: (self, isStatic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isStatic"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.VehicleShadowManager.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.VehicleShadowManager.reattachCompoundModel

- Kind: method
- Signature: (self, vehicle, oldCompoundModel, newCompoundModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "oldCompoundModel", 
      "newCompoundModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.VehicleShadowManager.registerCompoundModel

- Kind: method
- Signature: (self, compoundModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compoundModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.VehicleShadowManager.unregisterCompoundModel

- Kind: method
- Signature: (self, compoundModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compoundModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.VehicleShadowManager.updatePlayerTarget

- Kind: method
- Signature: (self, compoundModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compoundModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance._CAMERA_MIN_DIST_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.hangar_vehicle_appearance._HANGAR_TURRET_SHIFT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.hangar_vehicle_appearance._LoadStateNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_LoadStateNotifier__em", 
    "destroy", 
    "isLoaded", 
    "load", 
    "subscribe", 
    "unload", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_vehicle_appearance._LoadStateNotifier.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance._LoadStateNotifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance._LoadStateNotifier.isLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance._LoadStateNotifier"
}

### gui.hangar_vehicle_appearance._LoadStateNotifier.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance._LoadStateNotifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance._LoadStateNotifier.subscribe

- Kind: method
- Signature: (self, onLoadCallback, onUnloadCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance._LoadStateNotifier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onLoadCallback", 
      "onUnloadCallback"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance._LoadStateNotifier.unload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance._LoadStateNotifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance._LoadStateNotifier.unsubscribe

- Kind: method
- Signature: (self, onLoadCallback, onUnloadCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance._LoadStateNotifier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onLoadCallback", 
      "onUnloadCallback"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance._PROJECTION_DECAL_OVERLAPPING_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.hangar_vehicle_appearance._SHOULD_CHECK_DECAL_UNDER_GUN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.hangar_vehicle_appearance._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.hangar_vehicle_appearance.createVehicleComposition

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "gameObject", 
      "vehicleGameObject", 
      "prefabMap", 
      "followNodes", 
      "extraSlots", 
      "dynSlotNodes", 
      "extraSlotComponents", 
      "queue"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:CGF.GameObject>", 
      "", 
      "True", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/vehicle_composition.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### gui.hangar_vehicle_appearance.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.hangar_vehicle_appearance.g_tankActiveCamouflage

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_vehTypeDescrToSeason", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.active_vehicle.ActiveVehicleSeasonType"
}

### gui.hangar_vehicle_appearance.getExtraSlotMap

- Kind: function
- Signature: (vDesc, appearance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vDesc", 
      "appearance"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_composition.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.getObjectSlots

- Kind: function
- Signature: (typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "typeDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_composition.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.getProgectionDecalAspect

- Kind: function
- Signature: (slotDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "slotDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/slots.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.hangarCFG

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
    "filename": "scripts/client/gui/ClientHangarSpace.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.hasTurretRotator

- Kind: function
- Signature: (vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/vehicle_getter.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.makeCallbackWeak

- Kind: function
- Signature: (callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "callback"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/stricted_loading.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.hangar_vehicle_appearance.namedtuple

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

### gui.hangar_vehicle_appearance.nextTick

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_vehicle_appearance.removeComposition

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "gameObject", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/vehicle_composition.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance.viewitems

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

### gui.hangar_vehicle_appearance.viewvalues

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

- gui.hangar_vehicle_appearance.ActivateContext — DECLARES_METHOD → gui.hangar_vehicle_appearance.ActivateContext._asdict (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ActivateContext — DECLARES_METHOD → gui.hangar_vehicle_appearance.ActivateContext._make (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ActivateContext — DECLARES_METHOD → gui.hangar_vehicle_appearance.ActivateContext._replace (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ActivateContext — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.ActivateContext.collisions (Runtime property descriptor)
- gui.hangar_vehicle_appearance.ActivateContext — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.ActivateContext.dirtComponent (Runtime property descriptor)
- gui.hangar_vehicle_appearance.ActivateContext — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.ActivateContext.generalWheelsAnimator (Runtime property descriptor)
- gui.hangar_vehicle_appearance.ActivateContext — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.hangar_vehicle_appearance.AnchorHelper — DECLARES_METHOD → gui.hangar_vehicle_appearance.AnchorHelper._asdict (Runtime class dictionary)
- gui.hangar_vehicle_appearance.AnchorHelper — DECLARES_METHOD → gui.hangar_vehicle_appearance.AnchorHelper._make (Runtime class dictionary)
- gui.hangar_vehicle_appearance.AnchorHelper — DECLARES_METHOD → gui.hangar_vehicle_appearance.AnchorHelper._replace (Runtime class dictionary)
- gui.hangar_vehicle_appearance.AnchorHelper — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.AnchorHelper.attachedPartIdx (Runtime property descriptor)
- gui.hangar_vehicle_appearance.AnchorHelper — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.AnchorHelper.descriptor (Runtime property descriptor)
- gui.hangar_vehicle_appearance.AnchorHelper — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.AnchorHelper.location (Runtime property descriptor)
- gui.hangar_vehicle_appearance.AnchorHelper — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.AnchorHelper.partIdx (Runtime property descriptor)
- gui.hangar_vehicle_appearance.AnchorHelper — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.AnchorHelper.turretYaw (Runtime property descriptor)
- gui.hangar_vehicle_appearance.AnchorHelper — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.hangar_vehicle_appearance.AnchorId — DECLARES_METHOD → gui.hangar_vehicle_appearance.AnchorId._asdict (Runtime class dictionary)
- gui.hangar_vehicle_appearance.AnchorId — DECLARES_METHOD → gui.hangar_vehicle_appearance.AnchorId._make (Runtime class dictionary)
- gui.hangar_vehicle_appearance.AnchorId — DECLARES_METHOD → gui.hangar_vehicle_appearance.AnchorId._replace (Runtime class dictionary)
- gui.hangar_vehicle_appearance.AnchorId — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.AnchorId.areaId (Runtime property descriptor)
- gui.hangar_vehicle_appearance.AnchorId — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.AnchorId.regionIdx (Runtime property descriptor)
- gui.hangar_vehicle_appearance.AnchorId — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.AnchorId.slotType (Runtime property descriptor)
- gui.hangar_vehicle_appearance.AnchorId — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.hangar_vehicle_appearance.AnchorLocation — DECLARES_METHOD → gui.hangar_vehicle_appearance.AnchorLocation._asdict (Runtime class dictionary)
- gui.hangar_vehicle_appearance.AnchorLocation — DECLARES_METHOD → gui.hangar_vehicle_appearance.AnchorLocation._make (Runtime class dictionary)
- gui.hangar_vehicle_appearance.AnchorLocation — DECLARES_METHOD → gui.hangar_vehicle_appearance.AnchorLocation._replace (Runtime class dictionary)
- gui.hangar_vehicle_appearance.AnchorLocation — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.AnchorLocation.normal (Runtime property descriptor)
- gui.hangar_vehicle_appearance.AnchorLocation — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.AnchorLocation.position (Runtime property descriptor)
- gui.hangar_vehicle_appearance.AnchorLocation — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.AnchorLocation.up (Runtime property descriptor)
- gui.hangar_vehicle_appearance.AnchorLocation — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.hangar_vehicle_appearance.AnchorParams — DECLARES_METHOD → gui.hangar_vehicle_appearance.AnchorParams._asdict (Runtime class dictionary)
- gui.hangar_vehicle_appearance.AnchorParams — DECLARES_METHOD → gui.hangar_vehicle_appearance.AnchorParams._make (Runtime class dictionary)
- gui.hangar_vehicle_appearance.AnchorParams — DECLARES_METHOD → gui.hangar_vehicle_appearance.AnchorParams._replace (Runtime class dictionary)
- gui.hangar_vehicle_appearance.AnchorParams — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.AnchorParams.descriptor (Runtime property descriptor)
- gui.hangar_vehicle_appearance.AnchorParams — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.AnchorParams.id (Runtime property descriptor)
- gui.hangar_vehicle_appearance.AnchorParams — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.AnchorParams.location (Runtime property descriptor)
- gui.hangar_vehicle_appearance.AnchorParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.hangar_vehicle_appearance.ApplyArea — DECLARES_METHOD → gui.hangar_vehicle_appearance.ApplyArea.getAppliedCount (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ApplyArea — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.Area — INHERITS → vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- gui.hangar_vehicle_appearance.AttachmentType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.BaseCustomizationSlot — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.BaseCustomizationSlot.anchorDirection (Runtime property descriptor)
- gui.hangar_vehicle_appearance.BaseCustomizationSlot — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.BaseCustomizationSlot.anchorPosition (Runtime property descriptor)
- gui.hangar_vehicle_appearance.BaseCustomizationSlot — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.BaseCustomizationSlot.areaId (Runtime property descriptor)
- gui.hangar_vehicle_appearance.BaseCustomizationSlot — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.BaseCustomizationSlot.descriptor (Runtime property descriptor)
- gui.hangar_vehicle_appearance.BaseCustomizationSlot — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.BaseCustomizationSlot.regionIdx (Runtime property descriptor)
- gui.hangar_vehicle_appearance.BaseCustomizationSlot — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.BaseCustomizationSlot.slotId (Runtime property descriptor)
- gui.hangar_vehicle_appearance.BaseCustomizationSlot — INHERITS → gui.shared.gui_items.customization.slots.BaseSlot (Runtime class __bases__)
- gui.hangar_vehicle_appearance.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.CameraMovementStates — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.CameraRelatedEvents — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.hangar_vehicle_appearance.ColliderTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.EmblemSlot — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.EmblemSlot.applyToFabric (Runtime property descriptor)
- gui.hangar_vehicle_appearance.EmblemSlot — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.EmblemSlot.emblemId (Runtime property descriptor)
- gui.hangar_vehicle_appearance.EmblemSlot — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.EmblemSlot.hideIfDamaged (Runtime property descriptor)
- gui.hangar_vehicle_appearance.EmblemSlot — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.EmblemSlot.isMirrored (Runtime property descriptor)
- gui.hangar_vehicle_appearance.EmblemSlot — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.EmblemSlot.isUVProportional (Runtime property descriptor)
- gui.hangar_vehicle_appearance.EmblemSlot — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.EmblemSlot.rayEnd (Runtime property descriptor)
- gui.hangar_vehicle_appearance.EmblemSlot — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.EmblemSlot.rayStart (Runtime property descriptor)
- gui.hangar_vehicle_appearance.EmblemSlot — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.EmblemSlot.rayUp (Runtime property descriptor)
- gui.hangar_vehicle_appearance.EmblemSlot — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.EmblemSlot.size (Runtime property descriptor)
- gui.hangar_vehicle_appearance.EmblemSlot — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.EmblemSlot.slotId (Runtime property descriptor)
- gui.hangar_vehicle_appearance.EmblemSlot — INHERITS → gui.shared.gui_items.customization.slots.BaseSlot (Runtime class __bases__)
- gui.hangar_vehicle_appearance.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__activateDOF (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__interpolateDOF (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__interpolateFOV (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__normaliseAngle (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__onCameraSwitched (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__onFlybyFinished (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__onSetFovSetting (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__setCameraShift (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__setupCamera (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__setupFlightParams (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__startFlight (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__switchByCameraName (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem.activateCamera (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem.activateCameraFlyby (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem.cameraExists (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem.deactivateCameraFlyby (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem.enableMovementByMouse (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem.enablePlatoonMode (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem.findCameraGameObjectByName (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem.getCameraFlyBy (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem.getCurrentCameraName (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem.isCameraAdded (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem.isCameraSwitching (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem.moveCamera (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem.onCameraAdded (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem.onMappingLoaded (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem.onMappingUnloaded (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem.onOrbitCameraActivated (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem.resetCameraTarget (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem.setDOFParams (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem.setMinDist (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem.switchByCameraName (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem.switchToTank (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem.tick (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarCameraSystem.update (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem — INHERITS → CGF.System (Runtime class __bases__)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__applyAttachmentsVisibility (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__applyCustomization (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__applyToAnchorLocation (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__assembleModel (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__clearCustomLogicComponents (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__correctTurretYaw (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__doFinalSetup (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__fireResourcesLoadedEvent (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelper (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelperById (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getAttachedPartIdx (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getDecalCorners (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getEmblemAnchorHelper (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getGunNode (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getHullCentralPoint (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getStyleProgressionOutfitData (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getTurretYawForAnchor (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__handleAttachmentsUpdated (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__handleEntityUpdated (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsHelpers (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsParams (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__onAnimatorsLoaded (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__onAttachmentLoaded (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__onClanDBIDRetrieved (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__onItemsCacheSyncCompleted (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__onResourcesLoaded (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__onSettingsChanged (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__onVehicleChanged (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__reload (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__reloadShadowManagerTarget (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__setGunMatrix (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__setupModel (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__startBuild (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorHelperWithId (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorsParams (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updateCamouflage (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updateCustomLogicComponents (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updateDecals (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updatePaint (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updateProjectionDecals (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updateStyleProgression (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._connectCollider (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._getActiveOutfit (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._getColliderType (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._getGunPitch (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._getThisVehicleDossierInsigniaRank (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._getTurretYaw (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._initDirtComponent (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._recreateLinks (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._reloadColliderType (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._requestClanDBIDForStickers (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance._reset (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance.computeFullVehicleLength (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance.computeVehicleHeight (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance.computeVehicleLength (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance.destroy (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance.getAnchorParams (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance.getCentralPointForArea (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance.getGunPitch (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance.getVehicleCentralPoint (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance.isLoaded (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance.isReady (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance.onActivate (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance.recreate (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance.recreateRequired (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance.refresh (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance.remove (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance.rotateGunForAngle (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance.rotateGunToDefault (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance.rotateTurretForAnchor (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance.setCompositionReady (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance.updateAnchorsParams (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance.updateAttachments (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_METHOD → gui.hangar_vehicle_appearance.HangarVehicleAppearance.updateCustomization (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.HangarVehicleAppearance._cameraPartsIdx (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.HangarVehicleAppearance.attachments (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.HangarVehicleAppearance.collisions (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.HangarVehicleAppearance.compoundModel (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.HangarVehicleAppearance.fakeShadowDefinedInHullTexture (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.HangarVehicleAppearance.fashion (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.HangarVehicleAppearance.fashions (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.HangarVehicleAppearance.filter (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.HangarVehicleAppearance.id (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.HangarVehicleAppearance.isCompositionReady (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.HangarVehicleAppearance.isDestroyed (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.HangarVehicleAppearance.loadState (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.HangarVehicleAppearance.modelsSetParams (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.HangarVehicleAppearance.outfit (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.HangarVehicleAppearance.slotPrefabs (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.HangarVehicleAppearance.typeDescriptor (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.HangarVehicleAppearance.vehicleState (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.HangarVehicleAppearance.vehicleStickers (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance — INHERITS → cgf_client_common.prefab_loader.PrefabLoader (Runtime class __bases__)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.buyItems (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.createCtx (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.fini (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.getCtx (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.getItems (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.getPaints (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.getStyles (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.init (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.sellItem (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_METHOD → gui.hangar_vehicle_appearance.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.hangar_vehicle_appearance.ICustomizationService — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.hangar_vehicle_appearance.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.IGuiItemsFactory — DECLARES_METHOD → gui.hangar_vehicle_appearance.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory — DECLARES_METHOD → gui.hangar_vehicle_appearance.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory — DECLARES_METHOD → gui.hangar_vehicle_appearance.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory — DECLARES_METHOD → gui.hangar_vehicle_appearance.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory — DECLARES_METHOD → gui.hangar_vehicle_appearance.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory — DECLARES_METHOD → gui.hangar_vehicle_appearance.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory — DECLARES_METHOD → gui.hangar_vehicle_appearance.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory — DECLARES_METHOD → gui.hangar_vehicle_appearance.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory — DECLARES_METHOD → gui.hangar_vehicle_appearance.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory — DECLARES_METHOD → gui.hangar_vehicle_appearance.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory — DECLARES_METHOD → gui.hangar_vehicle_appearance.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory — DECLARES_METHOD → gui.hangar_vehicle_appearance.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory — DECLARES_METHOD → gui.hangar_vehicle_appearance.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory — DECLARES_METHOD → gui.hangar_vehicle_appearance.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory — DECLARES_METHOD → gui.hangar_vehicle_appearance.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory — DECLARES_METHOD → gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory — DECLARES_METHOD → gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory — DECLARES_METHOD → gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory — DECLARES_METHOD → gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory — DECLARES_METHOD → gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory — DECLARES_METHOD → gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory — DECLARES_METHOD → gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory — DECLARES_METHOD → gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory — DECLARES_METHOD → gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory — DECLARES_METHOD → gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.IItemsCache — DECLARES_METHOD → gui.hangar_vehicle_appearance.IItemsCache.fini (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IItemsCache — DECLARES_METHOD → gui.hangar_vehicle_appearance.IItemsCache.init (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IItemsCache — DECLARES_METHOD → gui.hangar_vehicle_appearance.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IItemsCache — DECLARES_METHOD → gui.hangar_vehicle_appearance.IItemsCache.update (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IItemsCache — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.hangar_vehicle_appearance.IItemsCache — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.IItemsCache.items (Runtime property descriptor)
- gui.hangar_vehicle_appearance.IItemsCache — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.IItemsCache.waitForSync (Runtime property descriptor)
- gui.hangar_vehicle_appearance.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.hangar_vehicle_appearance.ISettingsCore — DECLARES_METHOD → gui.hangar_vehicle_appearance.ISettingsCore.applySetting (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore — DECLARES_METHOD → gui.hangar_vehicle_appearance.ISettingsCore.applySettings (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore — DECLARES_METHOD → gui.hangar_vehicle_appearance.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore — DECLARES_METHOD → gui.hangar_vehicle_appearance.ISettingsCore.clear (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore — DECLARES_METHOD → gui.hangar_vehicle_appearance.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore — DECLARES_METHOD → gui.hangar_vehicle_appearance.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore — DECLARES_METHOD → gui.hangar_vehicle_appearance.ISettingsCore.fini (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore — DECLARES_METHOD → gui.hangar_vehicle_appearance.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore — DECLARES_METHOD → gui.hangar_vehicle_appearance.ISettingsCore.getSetting (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore — DECLARES_METHOD → gui.hangar_vehicle_appearance.ISettingsCore.init (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore — DECLARES_METHOD → gui.hangar_vehicle_appearance.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore — DECLARES_METHOD → gui.hangar_vehicle_appearance.ISettingsCore.packSettings (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore — DECLARES_METHOD → gui.hangar_vehicle_appearance.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore — DECLARES_METHOD → gui.hangar_vehicle_appearance.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore — DECLARES_METHOD → gui.hangar_vehicle_appearance.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore — DECLARES_METHOD → gui.hangar_vehicle_appearance.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.hangar_vehicle_appearance.ISettingsCore — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.ISettingsCore.isReady (Runtime property descriptor)
- gui.hangar_vehicle_appearance.ISettingsCore — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.ISettingsCore.options (Runtime property descriptor)
- gui.hangar_vehicle_appearance.ISettingsCore — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.hangar_vehicle_appearance.ISettingsCore — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.ISettingsCore.storages (Runtime property descriptor)
- gui.hangar_vehicle_appearance.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.ITurretAndGunAngles — DECLARES_METHOD → gui.hangar_vehicle_appearance.ITurretAndGunAngles.destroy (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ITurretAndGunAngles — DECLARES_METHOD → gui.hangar_vehicle_appearance.ITurretAndGunAngles.getGunPitch (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ITurretAndGunAngles — DECLARES_METHOD → gui.hangar_vehicle_appearance.ITurretAndGunAngles.getTurretYaw (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ITurretAndGunAngles — DECLARES_METHOD → gui.hangar_vehicle_appearance.ITurretAndGunAngles.init (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ITurretAndGunAngles — DECLARES_METHOD → gui.hangar_vehicle_appearance.ITurretAndGunAngles.reset (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ITurretAndGunAngles — DECLARES_METHOD → gui.hangar_vehicle_appearance.ITurretAndGunAngles.set (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ITurretAndGunAngles — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.List — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.hangar_vehicle_appearance.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- gui.hangar_vehicle_appearance.ModelsSetParams — DECLARES_METHOD → gui.hangar_vehicle_appearance.ModelsSetParams._asdict (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ModelsSetParams — DECLARES_METHOD → gui.hangar_vehicle_appearance.ModelsSetParams._make (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ModelsSetParams — DECLARES_METHOD → gui.hangar_vehicle_appearance.ModelsSetParams._replace (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ModelsSetParams — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.ModelsSetParams.attachments (Runtime property descriptor)
- gui.hangar_vehicle_appearance.ModelsSetParams — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.ModelsSetParams.skin (Runtime property descriptor)
- gui.hangar_vehicle_appearance.ModelsSetParams — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.ModelsSetParams.state (Runtime property descriptor)
- gui.hangar_vehicle_appearance.ModelsSetParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.hangar_vehicle_appearance.PrefabLoader — DECLARES_METHOD → gui.hangar_vehicle_appearance.PrefabLoader._PrefabLoader__startPrefabLoad (Runtime class dictionary)
- gui.hangar_vehicle_appearance.PrefabLoader — DECLARES_METHOD → gui.hangar_vehicle_appearance.PrefabLoader._cancelPrefabLoadRequests (Runtime class dictionary)
- gui.hangar_vehicle_appearance.PrefabLoader — DECLARES_METHOD → gui.hangar_vehicle_appearance.PrefabLoader._clearLoadingQueue (Runtime class dictionary)
- gui.hangar_vehicle_appearance.PrefabLoader — DECLARES_METHOD → gui.hangar_vehicle_appearance.PrefabLoader._destroy (Runtime class dictionary)
- gui.hangar_vehicle_appearance.PrefabLoader — DECLARES_METHOD → gui.hangar_vehicle_appearance.PrefabLoader._flushLoadingQueue (Runtime class dictionary)
- gui.hangar_vehicle_appearance.PrefabLoader — DECLARES_METHOD → gui.hangar_vehicle_appearance.PrefabLoader.isReady (Runtime class dictionary)
- gui.hangar_vehicle_appearance.PrefabLoader — DECLARES_METHOD → gui.hangar_vehicle_appearance.PrefabLoader.loadPrefab (Runtime class dictionary)
- gui.hangar_vehicle_appearance.PrefabLoader — INHERITS → cgf_client_common.game_object_holder.GameObjectHolder (Runtime class __bases__)
- gui.hangar_vehicle_appearance.PrefabsMapItem — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.PrefabsMapItem.path (Runtime property descriptor)
- gui.hangar_vehicle_appearance.PrefabsMapItem — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.PrefabsMapItem.slot (Runtime property descriptor)
- gui.hangar_vehicle_appearance.PrefabsMapItem — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.SimpleTurretRotator — DECLARES_METHOD → gui.hangar_vehicle_appearance.SimpleTurretRotator._SimpleTurretRotator__onTick (Runtime class dictionary)
- gui.hangar_vehicle_appearance.SimpleTurretRotator — DECLARES_METHOD → gui.hangar_vehicle_appearance.SimpleTurretRotator._SimpleTurretRotator__updateTurretMatrix (Runtime class dictionary)
- gui.hangar_vehicle_appearance.SimpleTurretRotator — DECLARES_METHOD → gui.hangar_vehicle_appearance.SimpleTurretRotator.destroy (Runtime class dictionary)
- gui.hangar_vehicle_appearance.SimpleTurretRotator — DECLARES_METHOD → gui.hangar_vehicle_appearance.SimpleTurretRotator.reset (Runtime class dictionary)
- gui.hangar_vehicle_appearance.SimpleTurretRotator — DECLARES_METHOD → gui.hangar_vehicle_appearance.SimpleTurretRotator.setEasing (Runtime class dictionary)
- gui.hangar_vehicle_appearance.SimpleTurretRotator — DECLARES_METHOD → gui.hangar_vehicle_appearance.SimpleTurretRotator.start (Runtime class dictionary)
- gui.hangar_vehicle_appearance.SimpleTurretRotator — DECLARES_METHOD → gui.hangar_vehicle_appearance.SimpleTurretRotator.stop (Runtime class dictionary)
- gui.hangar_vehicle_appearance.SimpleTurretRotator — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.SimpleTurretRotator.isStarted (Runtime property descriptor)
- gui.hangar_vehicle_appearance.SimpleTurretRotator — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.SimpleTurretRotator.turretMatrix (Runtime property descriptor)
- gui.hangar_vehicle_appearance.SimpleTurretRotator — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.SimpleTurretRotator.turretYaw (Runtime property descriptor)
- gui.hangar_vehicle_appearance.SimpleTurretRotator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.TankNodeNames — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.TankPartIndexes — DECLARES_METHOD → gui.hangar_vehicle_appearance.TankPartIndexes.getName (Runtime class dictionary)
- gui.hangar_vehicle_appearance.TankPartIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.TankPartNames — DECLARES_METHOD → gui.hangar_vehicle_appearance.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- gui.hangar_vehicle_appearance.TankPartNames — DECLARES_METHOD → gui.hangar_vehicle_appearance.TankPartNames.getIdx (Runtime class dictionary)
- gui.hangar_vehicle_appearance.TankPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.VehicleAppearanceComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.VehiclePartsTuple — DECLARES_METHOD → gui.hangar_vehicle_appearance.VehiclePartsTuple._asdict (Runtime class dictionary)
- gui.hangar_vehicle_appearance.VehiclePartsTuple — DECLARES_METHOD → gui.hangar_vehicle_appearance.VehiclePartsTuple._make (Runtime class dictionary)
- gui.hangar_vehicle_appearance.VehiclePartsTuple — DECLARES_METHOD → gui.hangar_vehicle_appearance.VehiclePartsTuple._replace (Runtime class dictionary)
- gui.hangar_vehicle_appearance.VehiclePartsTuple — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.VehiclePartsTuple.chassis (Runtime property descriptor)
- gui.hangar_vehicle_appearance.VehiclePartsTuple — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.VehiclePartsTuple.gun (Runtime property descriptor)
- gui.hangar_vehicle_appearance.VehiclePartsTuple — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.VehiclePartsTuple.hull (Runtime property descriptor)
- gui.hangar_vehicle_appearance.VehiclePartsTuple — DECLARES_PROPERTY → gui.hangar_vehicle_appearance.VehiclePartsTuple.turret (Runtime property descriptor)
- gui.hangar_vehicle_appearance.VehiclePartsTuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.hangar_vehicle_appearance.VehicleShadowManager — DECLARES_METHOD → gui.hangar_vehicle_appearance.VehicleShadowManager.activate (Runtime class dictionary)
- gui.hangar_vehicle_appearance.VehicleShadowManager — DECLARES_METHOD → gui.hangar_vehicle_appearance.VehicleShadowManager.changeCameraMode (Runtime class dictionary)
- gui.hangar_vehicle_appearance.VehicleShadowManager — DECLARES_METHOD → gui.hangar_vehicle_appearance.VehicleShadowManager.changePlayerTarget (Runtime class dictionary)
- gui.hangar_vehicle_appearance.VehicleShadowManager — DECLARES_METHOD → gui.hangar_vehicle_appearance.VehicleShadowManager.deactivate (Runtime class dictionary)
- gui.hangar_vehicle_appearance.VehicleShadowManager — DECLARES_METHOD → gui.hangar_vehicle_appearance.VehicleShadowManager.reattachCompoundModel (Runtime class dictionary)
- gui.hangar_vehicle_appearance.VehicleShadowManager — DECLARES_METHOD → gui.hangar_vehicle_appearance.VehicleShadowManager.registerCompoundModel (Runtime class dictionary)
- gui.hangar_vehicle_appearance.VehicleShadowManager — DECLARES_METHOD → gui.hangar_vehicle_appearance.VehicleShadowManager.unregisterCompoundModel (Runtime class dictionary)
- gui.hangar_vehicle_appearance.VehicleShadowManager — DECLARES_METHOD → gui.hangar_vehicle_appearance.VehicleShadowManager.updatePlayerTarget (Runtime class dictionary)
- gui.hangar_vehicle_appearance.VehicleShadowManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance._LoadStateNotifier — DECLARES_METHOD → gui.hangar_vehicle_appearance._LoadStateNotifier.destroy (Runtime class dictionary)
- gui.hangar_vehicle_appearance._LoadStateNotifier — DECLARES_METHOD → gui.hangar_vehicle_appearance._LoadStateNotifier.load (Runtime class dictionary)
- gui.hangar_vehicle_appearance._LoadStateNotifier — DECLARES_METHOD → gui.hangar_vehicle_appearance._LoadStateNotifier.subscribe (Runtime class dictionary)
- gui.hangar_vehicle_appearance._LoadStateNotifier — DECLARES_METHOD → gui.hangar_vehicle_appearance._LoadStateNotifier.unload (Runtime class dictionary)
- gui.hangar_vehicle_appearance._LoadStateNotifier — DECLARES_METHOD → gui.hangar_vehicle_appearance._LoadStateNotifier.unsubscribe (Runtime class dictionary)
- gui.hangar_vehicle_appearance._LoadStateNotifier — DECLARES_PROPERTY → gui.hangar_vehicle_appearance._LoadStateNotifier.isLoaded (Runtime property descriptor)
- gui.hangar_vehicle_appearance._LoadStateNotifier — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.hangar_vehicle_appearance — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.hangar_vehicle_appearance — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.hangar_vehicle_appearance — EXPOSES_RUNTIME_INSTANCE → gui.active_vehicle.ActiveVehicleSeasonType (Instance found in module global namespace)
- gui.hangar_vehicle_appearance — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.hangar_vehicle_appearance — IMPORTS → CGF (Runtime module namespace reference)
- gui.hangar_vehicle_appearance — IMPORTS → Event (Runtime module namespace reference)
- gui.hangar_vehicle_appearance — IMPORTS → GenericComponents (Runtime module namespace reference)
- gui.hangar_vehicle_appearance — IMPORTS → Math (Runtime module namespace reference)
- gui.hangar_vehicle_appearance — IMPORTS → VehicleStickers (Runtime module namespace reference)
- gui.hangar_vehicle_appearance — IMPORTS → Vehicular (Runtime module namespace reference)
- gui.hangar_vehicle_appearance — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.hangar_vehicle_appearance — IMPORTS → logging (Runtime module namespace reference)
- gui.hangar_vehicle_appearance — IMPORTS → math (Runtime module namespace reference)
- gui.hangar_vehicle_appearance — IMPORTS → math_utils (Runtime module namespace reference)
- gui.hangar_vehicle_appearance — IMPORTS → typing (Runtime module namespace reference)
- gui.hangar_vehicle_appearance — IMPORTS → vehicle_systems.camouflages (Runtime module namespace reference)
- gui.hangar_vehicle_appearance — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:49Z | runtime_introspection | Read-only REPL inventory: 395 symbols and 391 relationships.
