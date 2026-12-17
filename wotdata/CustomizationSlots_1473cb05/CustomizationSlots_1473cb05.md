# CustomizationSlots runtime API

- Module: CustomizationSlots
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:56Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### CustomizationSlots

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CustomizationSlotDescription", 
    "ProjectionDecalSlotDescription", 
    "String2StringMap", 
    "WrongSection", 
    "readCustomizationSlots"
  ]
}

### CustomizationSlots.CustomizationSlotDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "anchorDirection", 
    "anchorPosition", 
    "applyTo", 
    "slotId", 
    "type"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CustomizationSlots.CustomizationSlotDescription.anchorDirection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Vector3 in the local coordinates.

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomizationSlots.CustomizationSlotDescription"
}

### CustomizationSlots.CustomizationSlotDescription.anchorPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Vector3 in the local coordinates.

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomizationSlots.CustomizationSlotDescription"
}

### CustomizationSlots.CustomizationSlotDescription.applyTo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

c11n_constants.ApplyArea

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomizationSlots.CustomizationSlotDescription"
}

### CustomizationSlots.CustomizationSlotDescription.slotId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Int. id of slots anchors (through whole vehicle

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomizationSlots.CustomizationSlotDescription"
}

### CustomizationSlots.CustomizationSlotDescription.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

String; the type of anchor slot: see ALLOWED_SLOTS_ANCHORS constant.

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomizationSlots.CustomizationSlotDescription"
}

### CustomizationSlots.ProjectionDecalSlotDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "anchorDirection", 
    "anchorPosition", 
    "attachedParts", 
    "canBeMirroredVertically", 
    "clipAngle", 
    "compatibleModels", 
    "doubleSided", 
    "itemId", 
    "options", 
    "position", 
    "rotation", 
    "scale", 
    "scaleFactors", 
    "showOn", 
    "slotId", 
    "tags", 
    "type"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CustomizationSlots.ProjectionDecalSlotDescription.anchorDirection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Vector3 in the local coordinates.

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomizationSlots.ProjectionDecalSlotDescription"
}

### CustomizationSlots.ProjectionDecalSlotDescription.anchorPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Vector3 in the local coordinates.

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomizationSlots.ProjectionDecalSlotDescription"
}

### CustomizationSlots.ProjectionDecalSlotDescription.attachedParts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

dict[str:set[str]] partType:partName. Compatible vehicle parts

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomizationSlots.ProjectionDecalSlotDescription"
}

### CustomizationSlots.ProjectionDecalSlotDescription.canBeMirroredVertically

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Bool. Ability of projection decal to be vertically mirrored for this slot.

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomizationSlots.ProjectionDecalSlotDescription"
}

### CustomizationSlots.ProjectionDecalSlotDescription.clipAngle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

clip angle for projection decals

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomizationSlots.ProjectionDecalSlotDescription"
}

### CustomizationSlots.ProjectionDecalSlotDescription.compatibleModels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

list[str] Compatible vehicle models. Defines models where slot can be used

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomizationSlots.ProjectionDecalSlotDescription"
}

### CustomizationSlots.ProjectionDecalSlotDescription.doubleSided

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Bool. doubleSided (mirrored) property for for projection decal.

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomizationSlots.ProjectionDecalSlotDescription"
}

### CustomizationSlots.ProjectionDecalSlotDescription.itemId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

predefined Projection Decal id of the slot. Works for 'fixedFixedProjectionDecal'type.

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomizationSlots.ProjectionDecalSlotDescription"
}

### CustomizationSlots.ProjectionDecalSlotDescription.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

predefined Projection Decal options of the slot (see class Options in c11n_constants.py) Works for 'fixedFixedProjectionDecal'type.

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomizationSlots.ProjectionDecalSlotDescription"
}

### CustomizationSlots.ProjectionDecalSlotDescription.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Vector3 in the local coordinates.

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomizationSlots.ProjectionDecalSlotDescription"
}

### CustomizationSlots.ProjectionDecalSlotDescription.rotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Vector3 in the local coordinates. Rotation for projection decal.

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomizationSlots.ProjectionDecalSlotDescription"
}

### CustomizationSlots.ProjectionDecalSlotDescription.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Vector3. scale for projection decal.

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomizationSlots.ProjectionDecalSlotDescription"
}

### CustomizationSlots.ProjectionDecalSlotDescription.scaleFactors

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Vector3. options for scale factors, one may be chosen.

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomizationSlots.ProjectionDecalSlotDescription"
}

### CustomizationSlots.ProjectionDecalSlotDescription.showOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

c11n_constants.ApplyArea

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomizationSlots.ProjectionDecalSlotDescription"
}

### CustomizationSlots.ProjectionDecalSlotDescription.slotId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Int. id of slots anchors (through whole vehicle

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomizationSlots.ProjectionDecalSlotDescription"
}

### CustomizationSlots.ProjectionDecalSlotDescription.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

slot's tags

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomizationSlots.ProjectionDecalSlotDescription"
}

### CustomizationSlots.ProjectionDecalSlotDescription.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

String; the type of anchor slot: see ALLOWED_SLOTS_ANCHORS constant.

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomizationSlots.ProjectionDecalSlotDescription"
}

### CustomizationSlots.String2StringMap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "items"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CustomizationSlots.String2StringMap.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

items(self: CustomizationSlots.String2StringMap) -> iterator


Attributes JSON:
{
  "owner_class": "CustomizationSlots.String2StringMap", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "items(self: CustomizationSlots.String2StringMap) -> iterator\n", 
    "kind": "native_callable"
  }
}

### CustomizationSlots.WrongSection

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

### CustomizationSlots.readCustomizationSlots

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

readCustomizationSlots(arg0: BW::ScriptObject, arg1: ResMgr.DataSection, arg2: unicode) -> BW::ScriptTuple


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "readCustomizationSlots(arg0: BW::ScriptObject, arg1: ResMgr.DataSection, arg2: unicode) -> BW::ScriptTuple\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- CustomizationSlots.CustomizationSlotDescription — DECLARES_PROPERTY → CustomizationSlots.CustomizationSlotDescription.anchorDirection (Runtime property descriptor)
- CustomizationSlots.CustomizationSlotDescription — DECLARES_PROPERTY → CustomizationSlots.CustomizationSlotDescription.anchorPosition (Runtime property descriptor)
- CustomizationSlots.CustomizationSlotDescription — DECLARES_PROPERTY → CustomizationSlots.CustomizationSlotDescription.applyTo (Runtime property descriptor)
- CustomizationSlots.CustomizationSlotDescription — DECLARES_PROPERTY → CustomizationSlots.CustomizationSlotDescription.slotId (Runtime property descriptor)
- CustomizationSlots.CustomizationSlotDescription — DECLARES_PROPERTY → CustomizationSlots.CustomizationSlotDescription.type (Runtime property descriptor)
- CustomizationSlots.CustomizationSlotDescription — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CustomizationSlots.ProjectionDecalSlotDescription — DECLARES_PROPERTY → CustomizationSlots.ProjectionDecalSlotDescription.anchorDirection (Runtime property descriptor)
- CustomizationSlots.ProjectionDecalSlotDescription — DECLARES_PROPERTY → CustomizationSlots.ProjectionDecalSlotDescription.anchorPosition (Runtime property descriptor)
- CustomizationSlots.ProjectionDecalSlotDescription — DECLARES_PROPERTY → CustomizationSlots.ProjectionDecalSlotDescription.attachedParts (Runtime property descriptor)
- CustomizationSlots.ProjectionDecalSlotDescription — DECLARES_PROPERTY → CustomizationSlots.ProjectionDecalSlotDescription.canBeMirroredVertically (Runtime property descriptor)
- CustomizationSlots.ProjectionDecalSlotDescription — DECLARES_PROPERTY → CustomizationSlots.ProjectionDecalSlotDescription.clipAngle (Runtime property descriptor)
- CustomizationSlots.ProjectionDecalSlotDescription — DECLARES_PROPERTY → CustomizationSlots.ProjectionDecalSlotDescription.compatibleModels (Runtime property descriptor)
- CustomizationSlots.ProjectionDecalSlotDescription — DECLARES_PROPERTY → CustomizationSlots.ProjectionDecalSlotDescription.doubleSided (Runtime property descriptor)
- CustomizationSlots.ProjectionDecalSlotDescription — DECLARES_PROPERTY → CustomizationSlots.ProjectionDecalSlotDescription.itemId (Runtime property descriptor)
- CustomizationSlots.ProjectionDecalSlotDescription — DECLARES_PROPERTY → CustomizationSlots.ProjectionDecalSlotDescription.options (Runtime property descriptor)
- CustomizationSlots.ProjectionDecalSlotDescription — DECLARES_PROPERTY → CustomizationSlots.ProjectionDecalSlotDescription.position (Runtime property descriptor)
- CustomizationSlots.ProjectionDecalSlotDescription — DECLARES_PROPERTY → CustomizationSlots.ProjectionDecalSlotDescription.rotation (Runtime property descriptor)
- CustomizationSlots.ProjectionDecalSlotDescription — DECLARES_PROPERTY → CustomizationSlots.ProjectionDecalSlotDescription.scale (Runtime property descriptor)
- CustomizationSlots.ProjectionDecalSlotDescription — DECLARES_PROPERTY → CustomizationSlots.ProjectionDecalSlotDescription.scaleFactors (Runtime property descriptor)
- CustomizationSlots.ProjectionDecalSlotDescription — DECLARES_PROPERTY → CustomizationSlots.ProjectionDecalSlotDescription.showOn (Runtime property descriptor)
- CustomizationSlots.ProjectionDecalSlotDescription — DECLARES_PROPERTY → CustomizationSlots.ProjectionDecalSlotDescription.slotId (Runtime property descriptor)
- CustomizationSlots.ProjectionDecalSlotDescription — DECLARES_PROPERTY → CustomizationSlots.ProjectionDecalSlotDescription.tags (Runtime property descriptor)
- CustomizationSlots.ProjectionDecalSlotDescription — DECLARES_PROPERTY → CustomizationSlots.ProjectionDecalSlotDescription.type (Runtime property descriptor)
- CustomizationSlots.ProjectionDecalSlotDescription — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CustomizationSlots.String2StringMap — DECLARES_METHOD → CustomizationSlots.String2StringMap.items (Runtime class dictionary)
- CustomizationSlots.String2StringMap — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CustomizationSlots.WrongSection — INHERITS → exceptions.Exception (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:56Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 27 relationships.
