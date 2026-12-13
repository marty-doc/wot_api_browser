# holiday_ops_common.readers runtime API

- Module: holiday_ops_common.readers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:32Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### holiday_ops_common.readers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "Any", 
    "DEFAULT_OBJECT_UNLOCK_LEVEL", 
    "Dict", 
    "HOSoftException", 
    "List", 
    "OBJECT_MAX_LEVEL", 
    "OBJECT_MIN_LEVEL", 
    "Optional", 
    "ResMgr", 
    "SlotDescriptor", 
    "TOY_TYPES", 
    "ToyModelOverride", 
    "ToyTransformation", 
    "VariadicDiscountDescriptor", 
    "_readSlotSection", 
    "_readToyTransformationNode", 
    "_readToyTransformationsSection", 
    "_readVariadicDiscount", 
    "absolute_import", 
    "buildVariadicDiscountsCache", 
    "contextlib", 
    "intern", 
    "openSection", 
    "readSlots"
  ]
}

### holiday_ops_common.readers.DEFAULT_OBJECT_UNLOCK_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.readers.Dict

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

### holiday_ops_common.readers.HOSoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### holiday_ops_common.readers.List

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
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### holiday_ops_common.readers.OBJECT_MAX_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.readers.OBJECT_MIN_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.readers.SlotDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.readers.ToyModelOverride

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_FIELDS_MAP", 
    "_FLOAT_PARAMS", 
    "animationSequence", 
    "createModel", 
    "getUpdateDict", 
    "hangingAnimationSequence", 
    "hangingEffectName", 
    "maxAlphaDistance", 
    "minAlpha", 
    "modelOverride", 
    "regularEffectName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.readers.ToyModelOverride.createModel

- Kind: method
- Signature: (cls, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.readers.ToyModelOverride"
}

### holiday_ops_common.readers.ToyModelOverride.getUpdateDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.readers.ToyModelOverride"
}

### holiday_ops_common.readers.ToyTransformation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ToyTransformation(transform, modelOverride)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "modelOverride", 
    "transform"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### holiday_ops_common.readers.ToyTransformation._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.readers.ToyTransformation"
}

### holiday_ops_common.readers.ToyTransformation._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ToyTransformation object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "holiday_ops_common.readers.ToyTransformation"
}

### holiday_ops_common.readers.ToyTransformation._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ToyTransformation object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "holiday_ops_common.readers.ToyTransformation"
}

### holiday_ops_common.readers.ToyTransformation.modelOverride

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops_common.readers.ToyTransformation"
}

### holiday_ops_common.readers.ToyTransformation.transform

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops_common.readers.ToyTransformation"
}

### holiday_ops_common.readers.VariadicDiscountDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_firstGoodieId", 
    "_id", 
    "_lastGoodieId", 
    "_level", 
    "discountId", 
    "firstGoodieId", 
    "goodiesRange", 
    "lastGoodieId", 
    "level"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.readers.VariadicDiscountDescriptor.discountId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops_common.readers.VariadicDiscountDescriptor"
}

### holiday_ops_common.readers.VariadicDiscountDescriptor.firstGoodieId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops_common.readers.VariadicDiscountDescriptor"
}

### holiday_ops_common.readers.VariadicDiscountDescriptor.goodiesRange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops_common.readers.VariadicDiscountDescriptor"
}

### holiday_ops_common.readers.VariadicDiscountDescriptor.lastGoodieId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops_common.readers.VariadicDiscountDescriptor"
}

### holiday_ops_common.readers.VariadicDiscountDescriptor.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops_common.readers.VariadicDiscountDescriptor"
}

### holiday_ops_common.readers._readSlotSection

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.readers._readToyTransformationNode

- Kind: function
- Signature: (node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.readers._readToyTransformationsSection

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.readers._readVariadicDiscount

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.readers.buildVariadicDiscountsCache

- Kind: function
- Signature: (xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.readers.intern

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

### holiday_ops_common.readers.openSection

- Kind: function
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.readers.readSlots

- Kind: function
- Signature: (xmlPath)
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

- holiday_ops_common.readers.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- holiday_ops_common.readers.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- holiday_ops_common.readers.HOSoftException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- holiday_ops_common.readers.List — INHERITS → __builtin__.list (Runtime class __bases__)
- holiday_ops_common.readers.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- holiday_ops_common.readers.SlotDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.readers.ToyModelOverride — DECLARES_METHOD → holiday_ops_common.readers.ToyModelOverride.createModel (Runtime class dictionary)
- holiday_ops_common.readers.ToyModelOverride — DECLARES_METHOD → holiday_ops_common.readers.ToyModelOverride.getUpdateDict (Runtime class dictionary)
- holiday_ops_common.readers.ToyModelOverride — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.readers.ToyTransformation — DECLARES_METHOD → holiday_ops_common.readers.ToyTransformation._asdict (Runtime class dictionary)
- holiday_ops_common.readers.ToyTransformation — DECLARES_METHOD → holiday_ops_common.readers.ToyTransformation._make (Runtime class dictionary)
- holiday_ops_common.readers.ToyTransformation — DECLARES_METHOD → holiday_ops_common.readers.ToyTransformation._replace (Runtime class dictionary)
- holiday_ops_common.readers.ToyTransformation — DECLARES_PROPERTY → holiday_ops_common.readers.ToyTransformation.modelOverride (Runtime property descriptor)
- holiday_ops_common.readers.ToyTransformation — DECLARES_PROPERTY → holiday_ops_common.readers.ToyTransformation.transform (Runtime property descriptor)
- holiday_ops_common.readers.ToyTransformation — INHERITS → __builtin__.tuple (Runtime class __bases__)
- holiday_ops_common.readers.VariadicDiscountDescriptor — DECLARES_PROPERTY → holiday_ops_common.readers.VariadicDiscountDescriptor.discountId (Runtime property descriptor)
- holiday_ops_common.readers.VariadicDiscountDescriptor — DECLARES_PROPERTY → holiday_ops_common.readers.VariadicDiscountDescriptor.firstGoodieId (Runtime property descriptor)
- holiday_ops_common.readers.VariadicDiscountDescriptor — DECLARES_PROPERTY → holiday_ops_common.readers.VariadicDiscountDescriptor.goodiesRange (Runtime property descriptor)
- holiday_ops_common.readers.VariadicDiscountDescriptor — DECLARES_PROPERTY → holiday_ops_common.readers.VariadicDiscountDescriptor.lastGoodieId (Runtime property descriptor)
- holiday_ops_common.readers.VariadicDiscountDescriptor — DECLARES_PROPERTY → holiday_ops_common.readers.VariadicDiscountDescriptor.level (Runtime property descriptor)
- holiday_ops_common.readers.VariadicDiscountDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.readers — IMPORTS → ResMgr (Runtime module namespace reference)
- holiday_ops_common.readers — IMPORTS → contextlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:32Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 23 relationships.
