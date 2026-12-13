# items.readers.shared_readers runtime API

- Module: items.readers.shared_readers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:49Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### items.readers.shared_readers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "DeviceRepairMode", 
    "IS_BOT", 
    "IS_CLIENT", 
    "IS_EDITOR", 
    "IS_UE_EDITOR", 
    "ITEM_DEFS_PATH", 
    "Math", 
    "ResMgr", 
    "_ALLOWED_EMBLEM_SLOTS", 
    "_ALLOWED_MISC_SLOTS", 
    "_ALLOWED_PROJECTION_DECALS_ANCHORS", 
    "_ALLOWED_SLOTS_ANCHORS", 
    "_CUSTOMIZATION_CONSTANTS_PATH", 
    "_HANGERS_PATH", 
    "_initCustomizationConstants", 
    "_initHangers", 
    "_logger", 
    "_readAttachmentSlot", 
    "_readCompatibleModels", 
    "_readCustomizationSlot", 
    "_readEmblemSlot", 
    "_readMiscSlot", 
    "_readProjectionDecalSlot", 
    "_readRepairSpeedLimiter", 
    "_refDefaultCamouflageAttribute", 
    "_verifyMatchingSlotSettings", 
    "_verifySlotId", 
    "_xml", 
    "absolute_import", 
    "c11n_constants", 
    "component_constants", 
    "customizationSlotTagsValidator", 
    "deepcopy", 
    "division", 
    "filter", 
    "getAttachmentHangingEffect", 
    "getAttachmentHangingEffects", 
    "getAttachmentSlotScale", 
    "getAttachmentSlotSizes", 
    "getCustomizationSlotIdRanges", 
    "getHangerFromId", 
    "getHangers", 
    "getTypeInfoByName", 
    "intern", 
    "logging", 
    "readAllowedTags", 
    "readBuilder", 
    "readBuilders", 
    "readCamouflage", 
    "readCustomizationSlots", 
    "readDeviceHealthParams", 
    "readEmblemSlots", 
    "readFloatPair", 
    "readLodDist", 
    "readLodSettings", 
    "readModelsSets", 
    "readObjectSlots", 
    "readOrderedTagsOrEmpty", 
    "readPrefabsSets", 
    "readSlotPrefabs", 
    "readSwingingSettings", 
    "readTags", 
    "readUserText", 
    "shared_components", 
    "typing"
  ]
}

### items.readers.shared_readers.DeviceRepairMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "NORMAL", 
    "SLOWED", 
    "SUSPENDED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### items.readers.shared_readers.IS_BOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.readers.shared_readers.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.readers.shared_readers.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.readers.shared_readers.IS_UE_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.readers.shared_readers.ITEM_DEFS_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.readers.shared_readers._CUSTOMIZATION_CONSTANTS_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.readers.shared_readers._HANGERS_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.readers.shared_readers._initCustomizationConstants

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers._initHangers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers._logger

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

### items.readers.shared_readers._readAttachmentSlot

- Kind: function
- Signature: (ctx, subsection, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers._readCompatibleModels

- Kind: function
- Signature: (subsection, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers._readCustomizationSlot

- Kind: function
- Signature: (ctx, subsection, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers._readEmblemSlot

- Kind: function
- Signature: (ctx, subsection, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers._readMiscSlot

- Kind: function
- Signature: (ctx, subsection, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers._readProjectionDecalSlot

- Kind: function
- Signature: (ctx, subsection, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers._readRepairSpeedLimiter

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers._refDefaultCamouflageAttribute

- Kind: function
- Signature: (defaultCamo, attr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers._verifyMatchingSlotSettings

- Kind: function
- Signature: (xmlCtx, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers._verifySlotId

- Kind: function
- Signature: (ctx, slotType, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers.customizationSlotTagsValidator

- Kind: function
- Signature: (tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers.deepcopy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers.filter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ifilter(function or None, sequence) --> ifilter object

Return those items of sequence for which function(item) is true.
If function is None, return the items that are true.

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.readers.shared_readers.getAttachmentHangingEffect

- Kind: function
- Signature: (applyType, rarity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers.getAttachmentHangingEffects

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers.getAttachmentSlotScale

- Kind: function
- Signature: (applyType, baseSize, selectedSize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers.getAttachmentSlotSizes

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers.getCustomizationSlotIdRanges

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers.getHangerFromId

- Kind: function
- Signature: (id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers.getHangers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers.getTypeInfoByName

- Kind: function
- Signature: (typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers.intern

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers.readAllowedTags

- Kind: function
- Signature: (xmlCtx, section, subsectionName, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers.readBuilder

- Kind: function
- Signature: (xmlCtx, section, subsectionName, builderType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers.readBuilders

- Kind: function
- Signature: (xmlCtx, section, subsectionName, builderType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers.readCamouflage

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers.readCustomizationSlots

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers.readDeviceHealthParams

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers.readEmblemSlots

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers.readFloatPair

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers.readLodDist

- Kind: function
- Signature: (xmlCtx, section, subsectionName, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers.readLodSettings

- Kind: function
- Signature: (xmlCtx, section, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers.readModelsSets

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers.readObjectSlots

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers.readOrderedTagsOrEmpty

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers.readPrefabsSets

- Kind: function
- Signature: (section, prefabsKeys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers.readSlotPrefabs

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers.readSwingingSettings

- Kind: function
- Signature: (xmlCtx, section, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers.readTags

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.shared_readers.readUserText

- Kind: function
- Signature: (section)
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

- items.readers.shared_readers.DeviceRepairMode — INHERITS → enum.IntEnum (Runtime class __bases__)
- items.readers.shared_readers.filter — INHERITS → __builtin__.object (Runtime class __bases__)
- items.readers.shared_readers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- items.readers.shared_readers — IMPORTS → Math (Runtime module namespace reference)
- items.readers.shared_readers — IMPORTS → ResMgr (Runtime module namespace reference)
- items.readers.shared_readers — IMPORTS → items._xml (Runtime module namespace reference)
- items.readers.shared_readers — IMPORTS → items.components.c11n_constants (Runtime module namespace reference)
- items.readers.shared_readers — IMPORTS → items.components.component_constants (Runtime module namespace reference)
- items.readers.shared_readers — IMPORTS → items.components.shared_components (Runtime module namespace reference)
- items.readers.shared_readers — IMPORTS → logging (Runtime module namespace reference)
- items.readers.shared_readers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:49Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 11 relationships.
