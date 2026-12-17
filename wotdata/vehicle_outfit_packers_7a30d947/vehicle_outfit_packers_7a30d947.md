# vehicle_outfit.packers runtime API

- Module: vehicle_outfit.packers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:14Z
- Symbols: 92
- Resources: 0

## Runtime symbols

### vehicle_outfit.packers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "AttachmentComponent", 
    "AttachmentPacker", 
    "CamouflageComponent", 
    "CamouflagePacker", 
    "CustomizationPacker", 
    "CustomizationType", 
    "DecalComponent", 
    "DecalPacker", 
    "GUI_ITEM_TYPE", 
    "IS_EDITOR", 
    "InsigniaComponent", 
    "InsigniaPacker", 
    "LOG_WARNING", 
    "ModificationPacker", 
    "PaintComponent", 
    "PaintPacker", 
    "PersonalNumberComponent", 
    "PersonalNumberPacker", 
    "ProjectionDecalComponent", 
    "ProjectionDecalPacker", 
    "SequenceComponent", 
    "SequencePacker", 
    "SoftException", 
    "StatTrackerComponent", 
    "StatTrackerPacker", 
    "absolute_import", 
    "getItemByCompactDescr", 
    "isComponentComplex", 
    "long", 
    "makeIntCompactDescrByID", 
    "pickPacker", 
    "pickPackers", 
    "product"
  ]
}

### vehicle_outfit.packers.AttachmentComponent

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

### vehicle_outfit.packers.AttachmentComponent.isRotated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.packers.AttachmentComponent"
}

### vehicle_outfit.packers.AttachmentComponent.setScaleFactorId

- Kind: method
- Signature: (self, itemScaleFactorId, slotScaleFactorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.AttachmentComponent", 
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

### vehicle_outfit.packers.AttachmentPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getRawComponent", 
    "invalidate", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "vehicle_outfit.packers.CustomizationPacker"
  ]
}

### vehicle_outfit.packers.AttachmentPacker.getRawComponent

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.AttachmentPacker", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.AttachmentPacker.invalidate

- Kind: method
- Signature: (cls, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.AttachmentPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.AttachmentPacker.pack

- Kind: method
- Signature: (slot, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.AttachmentPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "slot", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.AttachmentPacker.unpack

- Kind: method
- Signature: (cls, slot, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.AttachmentPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "slot", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.CamouflageComponent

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

### vehicle_outfit.packers.CamouflageComponent.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.CamouflageComponent", 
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

### vehicle_outfit.packers.CamouflagePacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getRawComponent", 
    "invalidate", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "vehicle_outfit.packers.CustomizationPacker"
  ]
}

### vehicle_outfit.packers.CamouflagePacker.getRawComponent

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.CamouflagePacker", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.CamouflagePacker.invalidate

- Kind: method
- Signature: (cls, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.CamouflagePacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.CamouflagePacker.pack

- Kind: method
- Signature: (slot, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.CamouflagePacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "slot", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.CamouflagePacker.unpack

- Kind: method
- Signature: (cls, slot, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.CamouflagePacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "slot", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.CustomizationPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "create", 
    "getRawComponent", 
    "invalidate", 
    "pack", 
    "removePreview", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_outfit.packers.CustomizationPacker.create

- Kind: method
- Signature: (component, cType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.CustomizationPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "component", 
      "cType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.CustomizationPacker.getRawComponent

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.CustomizationPacker", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.CustomizationPacker.invalidate

- Kind: method
- Signature: (cls, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.CustomizationPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.CustomizationPacker.pack

- Kind: method
- Signature: (slot, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.CustomizationPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "slot", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.CustomizationPacker.removePreview

- Kind: method
- Signature: (cls, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.CustomizationPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.CustomizationPacker.unpack

- Kind: method
- Signature: (cls, slot, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.CustomizationPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "slot", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.CustomizationType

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

### vehicle_outfit.packers.DecalComponent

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

### vehicle_outfit.packers.DecalComponent.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.DecalComponent", 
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

### vehicle_outfit.packers.DecalPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_LOCK_SUBCOMP_ID", 
    "getRawComponent", 
    "invalidate", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "vehicle_outfit.packers.CustomizationPacker"
  ]
}

### vehicle_outfit.packers.DecalPacker.getRawComponent

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.DecalPacker", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.DecalPacker.invalidate

- Kind: method
- Signature: (cls, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.DecalPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.DecalPacker.pack

- Kind: method
- Signature: (slot, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.DecalPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "slot", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.DecalPacker.unpack

- Kind: method
- Signature: (cls, slot, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.DecalPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "slot", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.GUI_ITEM_TYPE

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

### vehicle_outfit.packers.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### vehicle_outfit.packers.InsigniaComponent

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

### vehicle_outfit.packers.InsigniaComponent.isGunInsignia

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.InsigniaComponent", 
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

### vehicle_outfit.packers.InsigniaPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getRawComponent", 
    "invalidate", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "vehicle_outfit.packers.CustomizationPacker"
  ]
}

### vehicle_outfit.packers.InsigniaPacker.getRawComponent

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.InsigniaPacker", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.InsigniaPacker.invalidate

- Kind: method
- Signature: (cls, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.InsigniaPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.InsigniaPacker.pack

- Kind: method
- Signature: (slot, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.InsigniaPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "slot", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.InsigniaPacker.unpack

- Kind: method
- Signature: (cls, slot, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.InsigniaPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "slot", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.LOG_WARNING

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
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### vehicle_outfit.packers.ModificationPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getRawComponent", 
    "invalidate", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "vehicle_outfit.packers.CustomizationPacker"
  ]
}

### vehicle_outfit.packers.ModificationPacker.getRawComponent

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.ModificationPacker", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.ModificationPacker.invalidate

- Kind: method
- Signature: (cls, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.ModificationPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.ModificationPacker.pack

- Kind: method
- Signature: (slot, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.ModificationPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "slot", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.ModificationPacker.unpack

- Kind: method
- Signature: (cls, slot, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.ModificationPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "slot", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.PaintComponent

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

### vehicle_outfit.packers.PaintComponent.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.PaintComponent", 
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

### vehicle_outfit.packers.PaintPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getRawComponent", 
    "invalidate", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "vehicle_outfit.packers.CustomizationPacker"
  ]
}

### vehicle_outfit.packers.PaintPacker.getRawComponent

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.PaintPacker", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.PaintPacker.invalidate

- Kind: method
- Signature: (cls, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.PaintPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.PaintPacker.pack

- Kind: method
- Signature: (slot, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.PaintPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "slot", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.PaintPacker.unpack

- Kind: method
- Signature: (cls, slot, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.PaintPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "slot", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.PersonalNumberComponent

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

### vehicle_outfit.packers.PersonalNumberComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.PersonalNumberComponent", 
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

### vehicle_outfit.packers.PersonalNumberComponent.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.PersonalNumberComponent", 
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

### vehicle_outfit.packers.PersonalNumberPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getRawComponent", 
    "invalidate", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "vehicle_outfit.packers.CustomizationPacker"
  ]
}

### vehicle_outfit.packers.PersonalNumberPacker.getRawComponent

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.PersonalNumberPacker", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.PersonalNumberPacker.invalidate

- Kind: method
- Signature: (cls, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.PersonalNumberPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.PersonalNumberPacker.pack

- Kind: method
- Signature: (slot, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.PersonalNumberPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "slot", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.PersonalNumberPacker.unpack

- Kind: method
- Signature: (cls, slot, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.PersonalNumberPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "slot", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.ProjectionDecalComponent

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

### vehicle_outfit.packers.ProjectionDecalComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.ProjectionDecalComponent", 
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

### vehicle_outfit.packers.ProjectionDecalComponent.isMirroredHorizontally

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.ProjectionDecalComponent", 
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

### vehicle_outfit.packers.ProjectionDecalComponent.isMirroredVertically

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.ProjectionDecalComponent", 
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

### vehicle_outfit.packers.ProjectionDecalComponent.matchingTag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.packers.ProjectionDecalComponent"
}

### vehicle_outfit.packers.ProjectionDecalPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STYLED_SLOT_ID", 
    "getRawComponent", 
    "invalidate", 
    "pack", 
    "removePreview", 
    "unpack"
  ], 
  "bases": [
    "vehicle_outfit.packers.CustomizationPacker"
  ]
}

### vehicle_outfit.packers.ProjectionDecalPacker.getRawComponent

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.ProjectionDecalPacker", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.ProjectionDecalPacker.invalidate

- Kind: method
- Signature: (cls, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.ProjectionDecalPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.ProjectionDecalPacker.pack

- Kind: method
- Signature: (slot, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.ProjectionDecalPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "slot", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.ProjectionDecalPacker.removePreview

- Kind: method
- Signature: (cls, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.ProjectionDecalPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.ProjectionDecalPacker.unpack

- Kind: method
- Signature: (cls, slot, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.ProjectionDecalPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "slot", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.SequenceComponent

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

### vehicle_outfit.packers.SequencePacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getRawComponent", 
    "invalidate", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "vehicle_outfit.packers.CustomizationPacker"
  ]
}

### vehicle_outfit.packers.SequencePacker.getRawComponent

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.SequencePacker", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.SequencePacker.invalidate

- Kind: method
- Signature: (cls, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.SequencePacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.SequencePacker.pack

- Kind: method
- Signature: (slot, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.SequencePacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "slot", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.SequencePacker.unpack

- Kind: method
- Signature: (cls, slot, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.SequencePacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "slot", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.SoftException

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

### vehicle_outfit.packers.StatTrackerComponent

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

### vehicle_outfit.packers.StatTrackerPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getRawComponent", 
    "invalidate", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "vehicle_outfit.packers.CustomizationPacker"
  ]
}

### vehicle_outfit.packers.StatTrackerPacker.getRawComponent

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.StatTrackerPacker", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.StatTrackerPacker.invalidate

- Kind: method
- Signature: (cls, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.StatTrackerPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.StatTrackerPacker.pack

- Kind: method
- Signature: (slot, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.StatTrackerPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "slot", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.StatTrackerPacker.unpack

- Kind: method
- Signature: (cls, slot, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_outfit.packers.StatTrackerPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "slot", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.getItemByCompactDescr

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

### vehicle_outfit.packers.isComponentComplex

- Kind: function
- Signature: (component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.long

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_outfit.packers.makeIntCompactDescrByID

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

### vehicle_outfit.packers.pickPacker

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
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.pickPackers

- Kind: function
- Signature: (itemTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemTypes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/packers.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_outfit.packers.product

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

product(*iterables) --> product object

Cartesian product of input iterables.  Equivalent to nested for-loops.

For example, product(A, B) returns the same as:  ((x,y) for x in A for y in B).
The leftmost iterators are in the outermost for-loop, so the output tuples
cycle in a manner similar to an odometer (with the rightmost element changing
on every iteration).

To compute the product of an iterable with itself, specify the number
of repetitions with the optional repeat keyword argument. For example,
product(A, repeat=4) means the same as product(A, A, A, A).

product('ab', range(3)) --> ('a',0) ('a',1) ('a',2) ('b',0) ('b',1) ('b',2)
product((0,1), (0,1), (0,1)) --> (0,0,0) (0,0,1) (0,1,0) (0,1,1) (1,0,0) ...

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicle_outfit.packers.AttachmentComponent — DECLARES_METHOD → vehicle_outfit.packers.AttachmentComponent.setScaleFactorId (Runtime class dictionary)
- vehicle_outfit.packers.AttachmentComponent — DECLARES_PROPERTY → vehicle_outfit.packers.AttachmentComponent.isRotated (Runtime property descriptor)
- vehicle_outfit.packers.AttachmentComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_outfit.packers.AttachmentPacker — DECLARES_METHOD → vehicle_outfit.packers.AttachmentPacker.getRawComponent (Runtime class dictionary)
- vehicle_outfit.packers.AttachmentPacker — DECLARES_METHOD → vehicle_outfit.packers.AttachmentPacker.invalidate (Runtime class dictionary)
- vehicle_outfit.packers.AttachmentPacker — DECLARES_METHOD → vehicle_outfit.packers.AttachmentPacker.pack (Runtime class dictionary)
- vehicle_outfit.packers.AttachmentPacker — DECLARES_METHOD → vehicle_outfit.packers.AttachmentPacker.unpack (Runtime class dictionary)
- vehicle_outfit.packers.AttachmentPacker — INHERITS → vehicle_outfit.packers.CustomizationPacker (Runtime class __bases__)
- vehicle_outfit.packers.CamouflageComponent — DECLARES_METHOD → vehicle_outfit.packers.CamouflageComponent.toDict (Runtime class dictionary)
- vehicle_outfit.packers.CamouflageComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_outfit.packers.CamouflagePacker — DECLARES_METHOD → vehicle_outfit.packers.CamouflagePacker.getRawComponent (Runtime class dictionary)
- vehicle_outfit.packers.CamouflagePacker — DECLARES_METHOD → vehicle_outfit.packers.CamouflagePacker.invalidate (Runtime class dictionary)
- vehicle_outfit.packers.CamouflagePacker — DECLARES_METHOD → vehicle_outfit.packers.CamouflagePacker.pack (Runtime class dictionary)
- vehicle_outfit.packers.CamouflagePacker — DECLARES_METHOD → vehicle_outfit.packers.CamouflagePacker.unpack (Runtime class dictionary)
- vehicle_outfit.packers.CamouflagePacker — INHERITS → vehicle_outfit.packers.CustomizationPacker (Runtime class __bases__)
- vehicle_outfit.packers.CustomizationPacker — DECLARES_METHOD → vehicle_outfit.packers.CustomizationPacker.create (Runtime class dictionary)
- vehicle_outfit.packers.CustomizationPacker — DECLARES_METHOD → vehicle_outfit.packers.CustomizationPacker.getRawComponent (Runtime class dictionary)
- vehicle_outfit.packers.CustomizationPacker — DECLARES_METHOD → vehicle_outfit.packers.CustomizationPacker.invalidate (Runtime class dictionary)
- vehicle_outfit.packers.CustomizationPacker — DECLARES_METHOD → vehicle_outfit.packers.CustomizationPacker.pack (Runtime class dictionary)
- vehicle_outfit.packers.CustomizationPacker — DECLARES_METHOD → vehicle_outfit.packers.CustomizationPacker.removePreview (Runtime class dictionary)
- vehicle_outfit.packers.CustomizationPacker — DECLARES_METHOD → vehicle_outfit.packers.CustomizationPacker.unpack (Runtime class dictionary)
- vehicle_outfit.packers.CustomizationPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_outfit.packers.CustomizationType — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_outfit.packers.DecalComponent — DECLARES_METHOD → vehicle_outfit.packers.DecalComponent.toDict (Runtime class dictionary)
- vehicle_outfit.packers.DecalComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_outfit.packers.DecalPacker — DECLARES_METHOD → vehicle_outfit.packers.DecalPacker.getRawComponent (Runtime class dictionary)
- vehicle_outfit.packers.DecalPacker — DECLARES_METHOD → vehicle_outfit.packers.DecalPacker.invalidate (Runtime class dictionary)
- vehicle_outfit.packers.DecalPacker — DECLARES_METHOD → vehicle_outfit.packers.DecalPacker.pack (Runtime class dictionary)
- vehicle_outfit.packers.DecalPacker — DECLARES_METHOD → vehicle_outfit.packers.DecalPacker.unpack (Runtime class dictionary)
- vehicle_outfit.packers.DecalPacker — INHERITS → vehicle_outfit.packers.CustomizationPacker (Runtime class __bases__)
- vehicle_outfit.packers.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- vehicle_outfit.packers.InsigniaComponent — DECLARES_METHOD → vehicle_outfit.packers.InsigniaComponent.isGunInsignia (Runtime class dictionary)
- vehicle_outfit.packers.InsigniaComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_outfit.packers.InsigniaPacker — DECLARES_METHOD → vehicle_outfit.packers.InsigniaPacker.getRawComponent (Runtime class dictionary)
- vehicle_outfit.packers.InsigniaPacker — DECLARES_METHOD → vehicle_outfit.packers.InsigniaPacker.invalidate (Runtime class dictionary)
- vehicle_outfit.packers.InsigniaPacker — DECLARES_METHOD → vehicle_outfit.packers.InsigniaPacker.pack (Runtime class dictionary)
- vehicle_outfit.packers.InsigniaPacker — DECLARES_METHOD → vehicle_outfit.packers.InsigniaPacker.unpack (Runtime class dictionary)
- vehicle_outfit.packers.InsigniaPacker — INHERITS → vehicle_outfit.packers.CustomizationPacker (Runtime class __bases__)
- vehicle_outfit.packers.ModificationPacker — DECLARES_METHOD → vehicle_outfit.packers.ModificationPacker.getRawComponent (Runtime class dictionary)
- vehicle_outfit.packers.ModificationPacker — DECLARES_METHOD → vehicle_outfit.packers.ModificationPacker.invalidate (Runtime class dictionary)
- vehicle_outfit.packers.ModificationPacker — DECLARES_METHOD → vehicle_outfit.packers.ModificationPacker.pack (Runtime class dictionary)
- vehicle_outfit.packers.ModificationPacker — DECLARES_METHOD → vehicle_outfit.packers.ModificationPacker.unpack (Runtime class dictionary)
- vehicle_outfit.packers.ModificationPacker — INHERITS → vehicle_outfit.packers.CustomizationPacker (Runtime class __bases__)
- vehicle_outfit.packers.PaintComponent — DECLARES_METHOD → vehicle_outfit.packers.PaintComponent.toDict (Runtime class dictionary)
- vehicle_outfit.packers.PaintComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_outfit.packers.PaintPacker — DECLARES_METHOD → vehicle_outfit.packers.PaintPacker.getRawComponent (Runtime class dictionary)
- vehicle_outfit.packers.PaintPacker — DECLARES_METHOD → vehicle_outfit.packers.PaintPacker.invalidate (Runtime class dictionary)
- vehicle_outfit.packers.PaintPacker — DECLARES_METHOD → vehicle_outfit.packers.PaintPacker.pack (Runtime class dictionary)
- vehicle_outfit.packers.PaintPacker — DECLARES_METHOD → vehicle_outfit.packers.PaintPacker.unpack (Runtime class dictionary)
- vehicle_outfit.packers.PaintPacker — INHERITS → vehicle_outfit.packers.CustomizationPacker (Runtime class __bases__)
- vehicle_outfit.packers.PersonalNumberComponent — DECLARES_METHOD → vehicle_outfit.packers.PersonalNumberComponent.isFilled (Runtime class dictionary)
- vehicle_outfit.packers.PersonalNumberComponent — DECLARES_METHOD → vehicle_outfit.packers.PersonalNumberComponent.toDict (Runtime class dictionary)
- vehicle_outfit.packers.PersonalNumberComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_outfit.packers.PersonalNumberPacker — DECLARES_METHOD → vehicle_outfit.packers.PersonalNumberPacker.getRawComponent (Runtime class dictionary)
- vehicle_outfit.packers.PersonalNumberPacker — DECLARES_METHOD → vehicle_outfit.packers.PersonalNumberPacker.invalidate (Runtime class dictionary)
- vehicle_outfit.packers.PersonalNumberPacker — DECLARES_METHOD → vehicle_outfit.packers.PersonalNumberPacker.pack (Runtime class dictionary)
- vehicle_outfit.packers.PersonalNumberPacker — DECLARES_METHOD → vehicle_outfit.packers.PersonalNumberPacker.unpack (Runtime class dictionary)
- vehicle_outfit.packers.PersonalNumberPacker — INHERITS → vehicle_outfit.packers.CustomizationPacker (Runtime class __bases__)
- vehicle_outfit.packers.ProjectionDecalComponent — DECLARES_METHOD → vehicle_outfit.packers.ProjectionDecalComponent.isFilled (Runtime class dictionary)
- vehicle_outfit.packers.ProjectionDecalComponent — DECLARES_METHOD → vehicle_outfit.packers.ProjectionDecalComponent.isMirroredHorizontally (Runtime class dictionary)
- vehicle_outfit.packers.ProjectionDecalComponent — DECLARES_METHOD → vehicle_outfit.packers.ProjectionDecalComponent.isMirroredVertically (Runtime class dictionary)
- vehicle_outfit.packers.ProjectionDecalComponent — DECLARES_PROPERTY → vehicle_outfit.packers.ProjectionDecalComponent.matchingTag (Runtime property descriptor)
- vehicle_outfit.packers.ProjectionDecalComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_outfit.packers.ProjectionDecalPacker — DECLARES_METHOD → vehicle_outfit.packers.ProjectionDecalPacker.getRawComponent (Runtime class dictionary)
- vehicle_outfit.packers.ProjectionDecalPacker — DECLARES_METHOD → vehicle_outfit.packers.ProjectionDecalPacker.invalidate (Runtime class dictionary)
- vehicle_outfit.packers.ProjectionDecalPacker — DECLARES_METHOD → vehicle_outfit.packers.ProjectionDecalPacker.pack (Runtime class dictionary)
- vehicle_outfit.packers.ProjectionDecalPacker — DECLARES_METHOD → vehicle_outfit.packers.ProjectionDecalPacker.removePreview (Runtime class dictionary)
- vehicle_outfit.packers.ProjectionDecalPacker — DECLARES_METHOD → vehicle_outfit.packers.ProjectionDecalPacker.unpack (Runtime class dictionary)
- vehicle_outfit.packers.ProjectionDecalPacker — INHERITS → vehicle_outfit.packers.CustomizationPacker (Runtime class __bases__)
- vehicle_outfit.packers.SequenceComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_outfit.packers.SequencePacker — DECLARES_METHOD → vehicle_outfit.packers.SequencePacker.getRawComponent (Runtime class dictionary)
- vehicle_outfit.packers.SequencePacker — DECLARES_METHOD → vehicle_outfit.packers.SequencePacker.invalidate (Runtime class dictionary)
- vehicle_outfit.packers.SequencePacker — DECLARES_METHOD → vehicle_outfit.packers.SequencePacker.pack (Runtime class dictionary)
- vehicle_outfit.packers.SequencePacker — DECLARES_METHOD → vehicle_outfit.packers.SequencePacker.unpack (Runtime class dictionary)
- vehicle_outfit.packers.SequencePacker — INHERITS → vehicle_outfit.packers.CustomizationPacker (Runtime class __bases__)
- vehicle_outfit.packers.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- vehicle_outfit.packers.StatTrackerComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_outfit.packers.StatTrackerPacker — DECLARES_METHOD → vehicle_outfit.packers.StatTrackerPacker.getRawComponent (Runtime class dictionary)
- vehicle_outfit.packers.StatTrackerPacker — DECLARES_METHOD → vehicle_outfit.packers.StatTrackerPacker.invalidate (Runtime class dictionary)
- vehicle_outfit.packers.StatTrackerPacker — DECLARES_METHOD → vehicle_outfit.packers.StatTrackerPacker.pack (Runtime class dictionary)
- vehicle_outfit.packers.StatTrackerPacker — DECLARES_METHOD → vehicle_outfit.packers.StatTrackerPacker.unpack (Runtime class dictionary)
- vehicle_outfit.packers.StatTrackerPacker — INHERITS → vehicle_outfit.packers.CustomizationPacker (Runtime class __bases__)
- vehicle_outfit.packers.long — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_outfit.packers.product — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:14Z | runtime_introspection | Read-only REPL inventory: 92 symbols and 84 relationships.
