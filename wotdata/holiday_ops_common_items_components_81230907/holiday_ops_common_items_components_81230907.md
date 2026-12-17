# holiday_ops_common.items.components runtime API

- Module: holiday_ops_common.items.components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:12Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### holiday_ops_common.items.components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "SlotDescriptor", 
    "ToyModelOverride", 
    "ToyTransformation", 
    "VariadicDiscountDescriptor", 
    "absolute_import", 
    "namedtuple"
  ]
}

### holiday_ops_common.items.components.SlotDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.items.components.ToyModelOverride

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### holiday_ops_common.items.components.ToyModelOverride.createModel

- Kind: method
- Signature: (cls, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.components.ToyModelOverride", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "node"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/items/components.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.items.components.ToyModelOverride.getUpdateDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.components.ToyModelOverride", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/items/components.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.items.components.ToyTransformation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ToyTransformation(transform, modelOverride)

Attributes JSON:
{
  "attribute_count": 6, 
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

### holiday_ops_common.items.components.ToyTransformation._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.components.ToyTransformation", 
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

### holiday_ops_common.items.components.ToyTransformation._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ToyTransformation object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.components.ToyTransformation", 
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

### holiday_ops_common.items.components.ToyTransformation._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ToyTransformation object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.components.ToyTransformation", 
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

### holiday_ops_common.items.components.ToyTransformation.modelOverride

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops_common.items.components.ToyTransformation"
}

### holiday_ops_common.items.components.ToyTransformation.transform

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops_common.items.components.ToyTransformation"
}

### holiday_ops_common.items.components.VariadicDiscountDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### holiday_ops_common.items.components.VariadicDiscountDescriptor.discountId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops_common.items.components.VariadicDiscountDescriptor"
}

### holiday_ops_common.items.components.VariadicDiscountDescriptor.firstGoodieId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops_common.items.components.VariadicDiscountDescriptor"
}

### holiday_ops_common.items.components.VariadicDiscountDescriptor.goodiesRange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops_common.items.components.VariadicDiscountDescriptor"
}

### holiday_ops_common.items.components.VariadicDiscountDescriptor.lastGoodieId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops_common.items.components.VariadicDiscountDescriptor"
}

### holiday_ops_common.items.components.VariadicDiscountDescriptor.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops_common.items.components.VariadicDiscountDescriptor"
}

### holiday_ops_common.items.components.namedtuple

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops_common.items.components.SlotDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.items.components.ToyModelOverride — DECLARES_METHOD → holiday_ops_common.items.components.ToyModelOverride.createModel (Runtime class dictionary)
- holiday_ops_common.items.components.ToyModelOverride — DECLARES_METHOD → holiday_ops_common.items.components.ToyModelOverride.getUpdateDict (Runtime class dictionary)
- holiday_ops_common.items.components.ToyModelOverride — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.items.components.ToyTransformation — DECLARES_METHOD → holiday_ops_common.items.components.ToyTransformation._asdict (Runtime class dictionary)
- holiday_ops_common.items.components.ToyTransformation — DECLARES_METHOD → holiday_ops_common.items.components.ToyTransformation._make (Runtime class dictionary)
- holiday_ops_common.items.components.ToyTransformation — DECLARES_METHOD → holiday_ops_common.items.components.ToyTransformation._replace (Runtime class dictionary)
- holiday_ops_common.items.components.ToyTransformation — DECLARES_PROPERTY → holiday_ops_common.items.components.ToyTransformation.modelOverride (Runtime property descriptor)
- holiday_ops_common.items.components.ToyTransformation — DECLARES_PROPERTY → holiday_ops_common.items.components.ToyTransformation.transform (Runtime property descriptor)
- holiday_ops_common.items.components.ToyTransformation — INHERITS → __builtin__.tuple (Runtime class __bases__)
- holiday_ops_common.items.components.VariadicDiscountDescriptor — DECLARES_PROPERTY → holiday_ops_common.items.components.VariadicDiscountDescriptor.discountId (Runtime property descriptor)
- holiday_ops_common.items.components.VariadicDiscountDescriptor — DECLARES_PROPERTY → holiday_ops_common.items.components.VariadicDiscountDescriptor.firstGoodieId (Runtime property descriptor)
- holiday_ops_common.items.components.VariadicDiscountDescriptor — DECLARES_PROPERTY → holiday_ops_common.items.components.VariadicDiscountDescriptor.goodiesRange (Runtime property descriptor)
- holiday_ops_common.items.components.VariadicDiscountDescriptor — DECLARES_PROPERTY → holiday_ops_common.items.components.VariadicDiscountDescriptor.lastGoodieId (Runtime property descriptor)
- holiday_ops_common.items.components.VariadicDiscountDescriptor — DECLARES_PROPERTY → holiday_ops_common.items.components.VariadicDiscountDescriptor.level (Runtime property descriptor)
- holiday_ops_common.items.components.VariadicDiscountDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:12Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 16 relationships.
