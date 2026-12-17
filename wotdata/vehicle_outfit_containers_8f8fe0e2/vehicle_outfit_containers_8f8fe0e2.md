# vehicle_outfit.containers runtime API

- Module: vehicle_outfit.containers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:14Z
- Symbols: 86
- Resources: 0

## Runtime symbols

### vehicle_outfit.containers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "AttachmentComponent", 
    "CamouflageComponent", 
    "CustomizationType", 
    "DecalComponent", 
    "DecalType", 
    "EMPTY_ITEM_ID", 
    "EmptyComponent", 
    "GUI_ITEM_TYPE", 
    "MultiSlot", 
    "OutfitContainer", 
    "PaintComponent", 
    "PersonalNumberComponent", 
    "ProjectionDecalComponent", 
    "ProjectionDecalMatchingTags", 
    "ProjectionDecalsMultiSlot", 
    "SequenceComponent", 
    "SlotData", 
    "SoftException", 
    "StatTrackerComponent", 
    "_logger", 
    "absolute_import", 
    "emptyComponent", 
    "first", 
    "getItemByCompactDescr", 
    "getItemType", 
    "logging", 
    "packers", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### vehicle_outfit.containers.AttachmentComponent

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

### vehicle_outfit.containers.AttachmentComponent.isRotated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.containers.AttachmentComponent"
}

### vehicle_outfit.containers.AttachmentComponent.setScaleFactorId

- Kind: method
- Signature: (self, itemScaleFactorId, slotScaleFactorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.AttachmentComponent", 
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

### vehicle_outfit.containers.CamouflageComponent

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

### vehicle_outfit.containers.CamouflageComponent.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.CamouflageComponent", 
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

### vehicle_outfit.containers.CustomizationType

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

### vehicle_outfit.containers.DecalComponent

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

### vehicle_outfit.containers.DecalComponent.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.DecalComponent", 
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

### vehicle_outfit.containers.DecalType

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

### vehicle_outfit.containers.EMPTY_ITEM_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicle_outfit.containers.EmptyComponent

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

### vehicle_outfit.containers.GUI_ITEM_TYPE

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

### vehicle_outfit.containers.MultiSlot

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

### vehicle_outfit.containers.MultiSlot._MultiSlot__isItemFitSlot

- Kind: method
- Signature: (self, itemDescriptor, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.MultiSlot", 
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

### vehicle_outfit.containers.MultiSlot._cloneEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.MultiSlot", 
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

### vehicle_outfit.containers.MultiSlot._validateType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.MultiSlot", 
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

### vehicle_outfit.containers.MultiSlot.adjust

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.MultiSlot", 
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

### vehicle_outfit.containers.MultiSlot.capacity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.MultiSlot", 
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

### vehicle_outfit.containers.MultiSlot.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.MultiSlot", 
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

### vehicle_outfit.containers.MultiSlot.diff

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.MultiSlot", 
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

### vehicle_outfit.containers.MultiSlot.discard

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.MultiSlot", 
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

### vehicle_outfit.containers.MultiSlot.getComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.MultiSlot", 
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

### vehicle_outfit.containers.MultiSlot.getItemCD

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.MultiSlot", 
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

### vehicle_outfit.containers.MultiSlot.getRegions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.MultiSlot", 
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

### vehicle_outfit.containers.MultiSlot.getSlotData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.MultiSlot", 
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

### vehicle_outfit.containers.MultiSlot.getTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.MultiSlot", 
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

### vehicle_outfit.containers.MultiSlot.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.MultiSlot", 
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

### vehicle_outfit.containers.MultiSlot.isEqual

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.MultiSlot", 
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

### vehicle_outfit.containers.MultiSlot.isLocked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.MultiSlot", 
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

### vehicle_outfit.containers.MultiSlot.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.MultiSlot", 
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

### vehicle_outfit.containers.MultiSlot.lock

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.MultiSlot", 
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

### vehicle_outfit.containers.MultiSlot.remove

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.MultiSlot", 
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

### vehicle_outfit.containers.MultiSlot.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.MultiSlot", 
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

### vehicle_outfit.containers.MultiSlot.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.MultiSlot", 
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

### vehicle_outfit.containers.OutfitContainer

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

### vehicle_outfit.containers.OutfitContainer.adjust

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.OutfitContainer", 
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

### vehicle_outfit.containers.OutfitContainer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.OutfitContainer", 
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

### vehicle_outfit.containers.OutfitContainer.diff

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.OutfitContainer", 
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

### vehicle_outfit.containers.OutfitContainer.discard

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.OutfitContainer", 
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

### vehicle_outfit.containers.OutfitContainer.getAreaID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.OutfitContainer", 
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

### vehicle_outfit.containers.OutfitContainer.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.OutfitContainer", 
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

### vehicle_outfit.containers.OutfitContainer.pack

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.OutfitContainer", 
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

### vehicle_outfit.containers.OutfitContainer.removePreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.OutfitContainer", 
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

### vehicle_outfit.containers.OutfitContainer.setSlotFor

- Kind: method
- Signature: (self, itemTypeID, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.OutfitContainer", 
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

### vehicle_outfit.containers.OutfitContainer.slotFor

- Kind: method
- Signature: (self, itemTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.OutfitContainer", 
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

### vehicle_outfit.containers.OutfitContainer.slots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.OutfitContainer", 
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

### vehicle_outfit.containers.OutfitContainer.unpack

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.OutfitContainer", 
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

### vehicle_outfit.containers.PaintComponent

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

### vehicle_outfit.containers.PaintComponent.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.PaintComponent", 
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

### vehicle_outfit.containers.PersonalNumberComponent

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

### vehicle_outfit.containers.PersonalNumberComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.PersonalNumberComponent", 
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

### vehicle_outfit.containers.PersonalNumberComponent.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.PersonalNumberComponent", 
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

### vehicle_outfit.containers.ProjectionDecalComponent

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

### vehicle_outfit.containers.ProjectionDecalComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.ProjectionDecalComponent", 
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

### vehicle_outfit.containers.ProjectionDecalComponent.isMirroredHorizontally

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.ProjectionDecalComponent", 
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

### vehicle_outfit.containers.ProjectionDecalComponent.isMirroredVertically

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.ProjectionDecalComponent", 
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

### vehicle_outfit.containers.ProjectionDecalComponent.matchingTag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.containers.ProjectionDecalComponent"
}

### vehicle_outfit.containers.ProjectionDecalMatchingTags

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

### vehicle_outfit.containers.ProjectionDecalsMultiSlot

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

### vehicle_outfit.containers.ProjectionDecalsMultiSlot._cloneEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.ProjectionDecalsMultiSlot", 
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

### vehicle_outfit.containers.ProjectionDecalsMultiSlot.add

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.ProjectionDecalsMultiSlot", 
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

### vehicle_outfit.containers.ProjectionDecalsMultiSlot.adjust

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.ProjectionDecalsMultiSlot", 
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

### vehicle_outfit.containers.ProjectionDecalsMultiSlot.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.ProjectionDecalsMultiSlot", 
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

### vehicle_outfit.containers.ProjectionDecalsMultiSlot.diff

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.ProjectionDecalsMultiSlot", 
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

### vehicle_outfit.containers.ProjectionDecalsMultiSlot.discard

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.ProjectionDecalsMultiSlot", 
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

### vehicle_outfit.containers.ProjectionDecalsMultiSlot.order

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.ProjectionDecalsMultiSlot", 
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

### vehicle_outfit.containers.ProjectionDecalsMultiSlot.remove

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.ProjectionDecalsMultiSlot", 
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

### vehicle_outfit.containers.ProjectionDecalsMultiSlot.reorder

- Kind: method
- Signature: (self, order)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.ProjectionDecalsMultiSlot", 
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

### vehicle_outfit.containers.ProjectionDecalsMultiSlot.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.ProjectionDecalsMultiSlot", 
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

### vehicle_outfit.containers.ProjectionDecalsMultiSlot.sortByTags

- Kind: method
- Signature: (self, slotsDescriptionsMap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.ProjectionDecalsMultiSlot", 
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

### vehicle_outfit.containers.SequenceComponent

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

### vehicle_outfit.containers.SlotData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "component", 
    "diff", 
    "intCD", 
    "isEmpty", 
    "isEqual", 
    "weakDiff"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_outfit.containers.SlotData.diff

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.SlotData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.containers.SlotData.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.SlotData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.containers.SlotData.isEqual

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.SlotData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.containers.SlotData.weakDiff

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.containers.SlotData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.containers.SoftException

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

### vehicle_outfit.containers.StatTrackerComponent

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

### vehicle_outfit.containers._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### vehicle_outfit.containers.emptyComponent

- Kind: function
- Signature: (itemTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.containers.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.containers.getItemByCompactDescr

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

### vehicle_outfit.containers.getItemType

- Kind: function
- Signature: (itemDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.containers.viewitems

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

### vehicle_outfit.containers.viewvalues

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

- vehicle_outfit.containers.AttachmentComponent — DECLARES_METHOD → vehicle_outfit.containers.AttachmentComponent.setScaleFactorId (Runtime class dictionary)
- vehicle_outfit.containers.AttachmentComponent — DECLARES_PROPERTY → vehicle_outfit.containers.AttachmentComponent.isRotated (Runtime property descriptor)
- vehicle_outfit.containers.AttachmentComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_outfit.containers.CamouflageComponent — DECLARES_METHOD → vehicle_outfit.containers.CamouflageComponent.toDict (Runtime class dictionary)
- vehicle_outfit.containers.CamouflageComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_outfit.containers.CustomizationType — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_outfit.containers.DecalComponent — DECLARES_METHOD → vehicle_outfit.containers.DecalComponent.toDict (Runtime class dictionary)
- vehicle_outfit.containers.DecalComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_outfit.containers.DecalType — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_outfit.containers.EmptyComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_outfit.containers.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- vehicle_outfit.containers.MultiSlot — DECLARES_METHOD → vehicle_outfit.containers.MultiSlot._MultiSlot__isItemFitSlot (Runtime class dictionary)
- vehicle_outfit.containers.MultiSlot — DECLARES_METHOD → vehicle_outfit.containers.MultiSlot._cloneEmpty (Runtime class dictionary)
- vehicle_outfit.containers.MultiSlot — DECLARES_METHOD → vehicle_outfit.containers.MultiSlot._validateType (Runtime class dictionary)
- vehicle_outfit.containers.MultiSlot — DECLARES_METHOD → vehicle_outfit.containers.MultiSlot.adjust (Runtime class dictionary)
- vehicle_outfit.containers.MultiSlot — DECLARES_METHOD → vehicle_outfit.containers.MultiSlot.capacity (Runtime class dictionary)
- vehicle_outfit.containers.MultiSlot — DECLARES_METHOD → vehicle_outfit.containers.MultiSlot.clear (Runtime class dictionary)
- vehicle_outfit.containers.MultiSlot — DECLARES_METHOD → vehicle_outfit.containers.MultiSlot.diff (Runtime class dictionary)
- vehicle_outfit.containers.MultiSlot — DECLARES_METHOD → vehicle_outfit.containers.MultiSlot.discard (Runtime class dictionary)
- vehicle_outfit.containers.MultiSlot — DECLARES_METHOD → vehicle_outfit.containers.MultiSlot.getComponent (Runtime class dictionary)
- vehicle_outfit.containers.MultiSlot — DECLARES_METHOD → vehicle_outfit.containers.MultiSlot.getItemCD (Runtime class dictionary)
- vehicle_outfit.containers.MultiSlot — DECLARES_METHOD → vehicle_outfit.containers.MultiSlot.getRegions (Runtime class dictionary)
- vehicle_outfit.containers.MultiSlot — DECLARES_METHOD → vehicle_outfit.containers.MultiSlot.getSlotData (Runtime class dictionary)
- vehicle_outfit.containers.MultiSlot — DECLARES_METHOD → vehicle_outfit.containers.MultiSlot.getTypes (Runtime class dictionary)
- vehicle_outfit.containers.MultiSlot — DECLARES_METHOD → vehicle_outfit.containers.MultiSlot.isEmpty (Runtime class dictionary)
- vehicle_outfit.containers.MultiSlot — DECLARES_METHOD → vehicle_outfit.containers.MultiSlot.isEqual (Runtime class dictionary)
- vehicle_outfit.containers.MultiSlot — DECLARES_METHOD → vehicle_outfit.containers.MultiSlot.isLocked (Runtime class dictionary)
- vehicle_outfit.containers.MultiSlot — DECLARES_METHOD → vehicle_outfit.containers.MultiSlot.items (Runtime class dictionary)
- vehicle_outfit.containers.MultiSlot — DECLARES_METHOD → vehicle_outfit.containers.MultiSlot.lock (Runtime class dictionary)
- vehicle_outfit.containers.MultiSlot — DECLARES_METHOD → vehicle_outfit.containers.MultiSlot.remove (Runtime class dictionary)
- vehicle_outfit.containers.MultiSlot — DECLARES_METHOD → vehicle_outfit.containers.MultiSlot.set (Runtime class dictionary)
- vehicle_outfit.containers.MultiSlot — DECLARES_METHOD → vehicle_outfit.containers.MultiSlot.values (Runtime class dictionary)
- vehicle_outfit.containers.MultiSlot — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_outfit.containers.OutfitContainer — DECLARES_METHOD → vehicle_outfit.containers.OutfitContainer.adjust (Runtime class dictionary)
- vehicle_outfit.containers.OutfitContainer — DECLARES_METHOD → vehicle_outfit.containers.OutfitContainer.clear (Runtime class dictionary)
- vehicle_outfit.containers.OutfitContainer — DECLARES_METHOD → vehicle_outfit.containers.OutfitContainer.diff (Runtime class dictionary)
- vehicle_outfit.containers.OutfitContainer — DECLARES_METHOD → vehicle_outfit.containers.OutfitContainer.discard (Runtime class dictionary)
- vehicle_outfit.containers.OutfitContainer — DECLARES_METHOD → vehicle_outfit.containers.OutfitContainer.getAreaID (Runtime class dictionary)
- vehicle_outfit.containers.OutfitContainer — DECLARES_METHOD → vehicle_outfit.containers.OutfitContainer.invalidate (Runtime class dictionary)
- vehicle_outfit.containers.OutfitContainer — DECLARES_METHOD → vehicle_outfit.containers.OutfitContainer.pack (Runtime class dictionary)
- vehicle_outfit.containers.OutfitContainer — DECLARES_METHOD → vehicle_outfit.containers.OutfitContainer.removePreview (Runtime class dictionary)
- vehicle_outfit.containers.OutfitContainer — DECLARES_METHOD → vehicle_outfit.containers.OutfitContainer.setSlotFor (Runtime class dictionary)
- vehicle_outfit.containers.OutfitContainer — DECLARES_METHOD → vehicle_outfit.containers.OutfitContainer.slotFor (Runtime class dictionary)
- vehicle_outfit.containers.OutfitContainer — DECLARES_METHOD → vehicle_outfit.containers.OutfitContainer.slots (Runtime class dictionary)
- vehicle_outfit.containers.OutfitContainer — DECLARES_METHOD → vehicle_outfit.containers.OutfitContainer.unpack (Runtime class dictionary)
- vehicle_outfit.containers.OutfitContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_outfit.containers.PaintComponent — DECLARES_METHOD → vehicle_outfit.containers.PaintComponent.toDict (Runtime class dictionary)
- vehicle_outfit.containers.PaintComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_outfit.containers.PersonalNumberComponent — DECLARES_METHOD → vehicle_outfit.containers.PersonalNumberComponent.isFilled (Runtime class dictionary)
- vehicle_outfit.containers.PersonalNumberComponent — DECLARES_METHOD → vehicle_outfit.containers.PersonalNumberComponent.toDict (Runtime class dictionary)
- vehicle_outfit.containers.PersonalNumberComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_outfit.containers.ProjectionDecalComponent — DECLARES_METHOD → vehicle_outfit.containers.ProjectionDecalComponent.isFilled (Runtime class dictionary)
- vehicle_outfit.containers.ProjectionDecalComponent — DECLARES_METHOD → vehicle_outfit.containers.ProjectionDecalComponent.isMirroredHorizontally (Runtime class dictionary)
- vehicle_outfit.containers.ProjectionDecalComponent — DECLARES_METHOD → vehicle_outfit.containers.ProjectionDecalComponent.isMirroredVertically (Runtime class dictionary)
- vehicle_outfit.containers.ProjectionDecalComponent — DECLARES_PROPERTY → vehicle_outfit.containers.ProjectionDecalComponent.matchingTag (Runtime property descriptor)
- vehicle_outfit.containers.ProjectionDecalComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_outfit.containers.ProjectionDecalMatchingTags — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_outfit.containers.ProjectionDecalsMultiSlot — DECLARES_METHOD → vehicle_outfit.containers.ProjectionDecalsMultiSlot._cloneEmpty (Runtime class dictionary)
- vehicle_outfit.containers.ProjectionDecalsMultiSlot — DECLARES_METHOD → vehicle_outfit.containers.ProjectionDecalsMultiSlot.add (Runtime class dictionary)
- vehicle_outfit.containers.ProjectionDecalsMultiSlot — DECLARES_METHOD → vehicle_outfit.containers.ProjectionDecalsMultiSlot.adjust (Runtime class dictionary)
- vehicle_outfit.containers.ProjectionDecalsMultiSlot — DECLARES_METHOD → vehicle_outfit.containers.ProjectionDecalsMultiSlot.clear (Runtime class dictionary)
- vehicle_outfit.containers.ProjectionDecalsMultiSlot — DECLARES_METHOD → vehicle_outfit.containers.ProjectionDecalsMultiSlot.diff (Runtime class dictionary)
- vehicle_outfit.containers.ProjectionDecalsMultiSlot — DECLARES_METHOD → vehicle_outfit.containers.ProjectionDecalsMultiSlot.discard (Runtime class dictionary)
- vehicle_outfit.containers.ProjectionDecalsMultiSlot — DECLARES_METHOD → vehicle_outfit.containers.ProjectionDecalsMultiSlot.order (Runtime class dictionary)
- vehicle_outfit.containers.ProjectionDecalsMultiSlot — DECLARES_METHOD → vehicle_outfit.containers.ProjectionDecalsMultiSlot.remove (Runtime class dictionary)
- vehicle_outfit.containers.ProjectionDecalsMultiSlot — DECLARES_METHOD → vehicle_outfit.containers.ProjectionDecalsMultiSlot.reorder (Runtime class dictionary)
- vehicle_outfit.containers.ProjectionDecalsMultiSlot — DECLARES_METHOD → vehicle_outfit.containers.ProjectionDecalsMultiSlot.set (Runtime class dictionary)
- vehicle_outfit.containers.ProjectionDecalsMultiSlot — DECLARES_METHOD → vehicle_outfit.containers.ProjectionDecalsMultiSlot.sortByTags (Runtime class dictionary)
- vehicle_outfit.containers.ProjectionDecalsMultiSlot — INHERITS → vehicle_outfit.containers.MultiSlot (Runtime class __bases__)
- vehicle_outfit.containers.SequenceComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_outfit.containers.SlotData — DECLARES_METHOD → vehicle_outfit.containers.SlotData.diff (Runtime class dictionary)
- vehicle_outfit.containers.SlotData — DECLARES_METHOD → vehicle_outfit.containers.SlotData.isEmpty (Runtime class dictionary)
- vehicle_outfit.containers.SlotData — DECLARES_METHOD → vehicle_outfit.containers.SlotData.isEqual (Runtime class dictionary)
- vehicle_outfit.containers.SlotData — DECLARES_METHOD → vehicle_outfit.containers.SlotData.weakDiff (Runtime class dictionary)
- vehicle_outfit.containers.SlotData — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_outfit.containers.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- vehicle_outfit.containers.StatTrackerComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_outfit.containers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- vehicle_outfit.containers — IMPORTS → logging (Runtime module namespace reference)
- vehicle_outfit.containers — IMPORTS → typing (Runtime module namespace reference)
- vehicle_outfit.containers — IMPORTS → vehicle_outfit.packers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:14Z | runtime_introspection | Read-only REPL inventory: 86 symbols and 81 relationships.
