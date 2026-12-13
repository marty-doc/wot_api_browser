# serializable_types.customizations runtime API

- Module: serializable_types.customizations
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:49Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### serializable_types.customizations

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "AttachmentComponent", 
    "CUSTOMIZATION_CLASSES", 
    "CUSTOMIZATION_CLASS_LIST", 
    "CamouflageComponent", 
    "CustomizationOutfit", 
    "DecalComponent", 
    "InsigniaComponent", 
    "PaintComponent", 
    "PersonalNumberComponent", 
    "ProjectionDecalComponent", 
    "SequenceComponent", 
    "SerializableComponentChildType", 
    "StatTrackerComponent", 
    "absolute_import", 
    "attachment", 
    "camouflage", 
    "customization_outfit", 
    "decal", 
    "getAllItemsFromOutfit", 
    "insignia", 
    "paint", 
    "parseC11sComponentDescr", 
    "parseCompDescr", 
    "personal_number", 
    "projection_decal", 
    "sequence", 
    "stat_tracker"
  ]
}

### serializable_types.customizations.AttachmentComponent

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

### serializable_types.customizations.AttachmentComponent.isRotated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serializable_types.customizations.AttachmentComponent"
}

### serializable_types.customizations.AttachmentComponent.setScaleFactorId

- Kind: method
- Signature: (self, itemScaleFactorId, slotScaleFactorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.AttachmentComponent"
}

### serializable_types.customizations.CamouflageComponent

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

### serializable_types.customizations.CamouflageComponent.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.CamouflageComponent"
}

### serializable_types.customizations.CustomizationOutfit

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

### serializable_types.customizations.CustomizationOutfit.applyAreaBitmaskToDict

- Kind: method
- Signature: (components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

### serializable_types.customizations.CustomizationOutfit.applyDiff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

### serializable_types.customizations.CustomizationOutfit.countComponents

- Kind: method
- Signature: (self, componentId, typeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

### serializable_types.customizations.CustomizationOutfit.dismountComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

### serializable_types.customizations.CustomizationOutfit.dismountUnsuitableComponents

- Kind: method
- Signature: (self, vehDescr, oldVehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

### serializable_types.customizations.CustomizationOutfit.empty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

### serializable_types.customizations.CustomizationOutfit.getDiff

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

### serializable_types.customizations.CustomizationOutfit.getGunInsignias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

### serializable_types.customizations.CustomizationOutfit.getInvisibilityCamouflageId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

### serializable_types.customizations.CustomizationOutfit.makeCompDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

### serializable_types.customizations.CustomizationOutfit.removeComponent

- Kind: method
- Signature: (self, componentId, typeId, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

### serializable_types.customizations.CustomizationOutfit.removeComponents

- Kind: method
- Signature: (self, typeIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

### serializable_types.customizations.CustomizationOutfit.shrinkAreaBitmask

- Kind: method
- Signature: (components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

### serializable_types.customizations.CustomizationOutfit.slotIdToDict

- Kind: method
- Signature: (components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

### serializable_types.customizations.CustomizationOutfit.wipe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

### serializable_types.customizations.DecalComponent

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

### serializable_types.customizations.DecalComponent.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.DecalComponent"
}

### serializable_types.customizations.InsigniaComponent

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

### serializable_types.customizations.InsigniaComponent.isGunInsignia

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.InsigniaComponent"
}

### serializable_types.customizations.PaintComponent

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

### serializable_types.customizations.PaintComponent.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.PaintComponent"
}

### serializable_types.customizations.PersonalNumberComponent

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

### serializable_types.customizations.PersonalNumberComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.PersonalNumberComponent"
}

### serializable_types.customizations.PersonalNumberComponent.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.PersonalNumberComponent"
}

### serializable_types.customizations.ProjectionDecalComponent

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

### serializable_types.customizations.ProjectionDecalComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.ProjectionDecalComponent"
}

### serializable_types.customizations.ProjectionDecalComponent.isMirroredHorizontally

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.ProjectionDecalComponent"
}

### serializable_types.customizations.ProjectionDecalComponent.isMirroredVertically

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serializable_types.customizations.ProjectionDecalComponent"
}

### serializable_types.customizations.ProjectionDecalComponent.matchingTag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serializable_types.customizations.ProjectionDecalComponent"
}

### serializable_types.customizations.SequenceComponent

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

### serializable_types.customizations.StatTrackerComponent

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

### serializable_types.customizations.getAllItemsFromOutfit

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serializable_types.customizations.parseC11sComponentDescr

- Kind: function
- Signature: (customizationElementCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### serializable_types.customizations.parseCompDescr

- Kind: function
- Signature: (CUSTOMIZATION_CLASSES, customizationElementCompDescr)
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

- serializable_types.customizations.AttachmentComponent — DECLARES_METHOD → serializable_types.customizations.AttachmentComponent.setScaleFactorId (Runtime class dictionary)
- serializable_types.customizations.AttachmentComponent — DECLARES_PROPERTY → serializable_types.customizations.AttachmentComponent.isRotated (Runtime property descriptor)
- serializable_types.customizations.AttachmentComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.CamouflageComponent — DECLARES_METHOD → serializable_types.customizations.CamouflageComponent.toDict (Runtime class dictionary)
- serializable_types.customizations.CamouflageComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.CustomizationOutfit — DECLARES_METHOD → serializable_types.customizations.CustomizationOutfit.applyAreaBitmaskToDict (Runtime class dictionary)
- serializable_types.customizations.CustomizationOutfit — DECLARES_METHOD → serializable_types.customizations.CustomizationOutfit.applyDiff (Runtime class dictionary)
- serializable_types.customizations.CustomizationOutfit — DECLARES_METHOD → serializable_types.customizations.CustomizationOutfit.countComponents (Runtime class dictionary)
- serializable_types.customizations.CustomizationOutfit — DECLARES_METHOD → serializable_types.customizations.CustomizationOutfit.dismountComponents (Runtime class dictionary)
- serializable_types.customizations.CustomizationOutfit — DECLARES_METHOD → serializable_types.customizations.CustomizationOutfit.dismountUnsuitableComponents (Runtime class dictionary)
- serializable_types.customizations.CustomizationOutfit — DECLARES_METHOD → serializable_types.customizations.CustomizationOutfit.getDiff (Runtime class dictionary)
- serializable_types.customizations.CustomizationOutfit — DECLARES_METHOD → serializable_types.customizations.CustomizationOutfit.getGunInsignias (Runtime class dictionary)
- serializable_types.customizations.CustomizationOutfit — DECLARES_METHOD → serializable_types.customizations.CustomizationOutfit.getInvisibilityCamouflageId (Runtime class dictionary)
- serializable_types.customizations.CustomizationOutfit — DECLARES_METHOD → serializable_types.customizations.CustomizationOutfit.makeCompDescr (Runtime class dictionary)
- serializable_types.customizations.CustomizationOutfit — DECLARES_METHOD → serializable_types.customizations.CustomizationOutfit.removeComponent (Runtime class dictionary)
- serializable_types.customizations.CustomizationOutfit — DECLARES_METHOD → serializable_types.customizations.CustomizationOutfit.removeComponents (Runtime class dictionary)
- serializable_types.customizations.CustomizationOutfit — DECLARES_METHOD → serializable_types.customizations.CustomizationOutfit.shrinkAreaBitmask (Runtime class dictionary)
- serializable_types.customizations.CustomizationOutfit — DECLARES_METHOD → serializable_types.customizations.CustomizationOutfit.slotIdToDict (Runtime class dictionary)
- serializable_types.customizations.CustomizationOutfit — DECLARES_METHOD → serializable_types.customizations.CustomizationOutfit.wipe (Runtime class dictionary)
- serializable_types.customizations.CustomizationOutfit — DECLARES_PROPERTY → serializable_types.customizations.CustomizationOutfit.empty (Runtime property descriptor)
- serializable_types.customizations.CustomizationOutfit — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.DecalComponent — DECLARES_METHOD → serializable_types.customizations.DecalComponent.toDict (Runtime class dictionary)
- serializable_types.customizations.DecalComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.InsigniaComponent — DECLARES_METHOD → serializable_types.customizations.InsigniaComponent.isGunInsignia (Runtime class dictionary)
- serializable_types.customizations.InsigniaComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.PaintComponent — DECLARES_METHOD → serializable_types.customizations.PaintComponent.toDict (Runtime class dictionary)
- serializable_types.customizations.PaintComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.PersonalNumberComponent — DECLARES_METHOD → serializable_types.customizations.PersonalNumberComponent.isFilled (Runtime class dictionary)
- serializable_types.customizations.PersonalNumberComponent — DECLARES_METHOD → serializable_types.customizations.PersonalNumberComponent.toDict (Runtime class dictionary)
- serializable_types.customizations.PersonalNumberComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.ProjectionDecalComponent — DECLARES_METHOD → serializable_types.customizations.ProjectionDecalComponent.isFilled (Runtime class dictionary)
- serializable_types.customizations.ProjectionDecalComponent — DECLARES_METHOD → serializable_types.customizations.ProjectionDecalComponent.isMirroredHorizontally (Runtime class dictionary)
- serializable_types.customizations.ProjectionDecalComponent — DECLARES_METHOD → serializable_types.customizations.ProjectionDecalComponent.isMirroredVertically (Runtime class dictionary)
- serializable_types.customizations.ProjectionDecalComponent — DECLARES_PROPERTY → serializable_types.customizations.ProjectionDecalComponent.matchingTag (Runtime property descriptor)
- serializable_types.customizations.ProjectionDecalComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.SequenceComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.StatTrackerComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations — IMPORTS → serializable_types.customizations.attachment (Runtime module namespace reference)
- serializable_types.customizations — IMPORTS → serializable_types.customizations.camouflage (Runtime module namespace reference)
- serializable_types.customizations — IMPORTS → serializable_types.customizations.customization_outfit (Runtime module namespace reference)
- serializable_types.customizations — IMPORTS → serializable_types.customizations.decal (Runtime module namespace reference)
- serializable_types.customizations — IMPORTS → serializable_types.customizations.insignia (Runtime module namespace reference)
- serializable_types.customizations — IMPORTS → serializable_types.customizations.paint (Runtime module namespace reference)
- serializable_types.customizations — IMPORTS → serializable_types.customizations.personal_number (Runtime module namespace reference)
- serializable_types.customizations — IMPORTS → serializable_types.customizations.projection_decal (Runtime module namespace reference)
- serializable_types.customizations — IMPORTS → serializable_types.customizations.sequence (Runtime module namespace reference)
- serializable_types.customizations — IMPORTS → serializable_types.customizations.stat_tracker (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:49Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 47 relationships.
