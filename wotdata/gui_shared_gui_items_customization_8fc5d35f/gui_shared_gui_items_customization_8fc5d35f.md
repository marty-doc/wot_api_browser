# gui.shared.gui_items.customization runtime API

- Module: gui.shared.gui_items.customization
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:44:58Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.customization

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "C11nStyleProgressData", 
    "CustomizationTooltipContext", 
    "ProjectionDecalDirectionTags", 
    "absolute_import", 
    "c11n_items", 
    "directionByTag", 
    "first", 
    "isNeedToMirrorProjectionDecal", 
    "namedtuple", 
    "slots"
  ]
}

### gui.shared.gui_items.customization.C11nStyleProgressData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

C11nStyleProgressData(styleID, branch, level)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "branch", 
    "level", 
    "styleID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.gui_items.customization.C11nStyleProgressData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.C11nStyleProgressData", 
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

### gui.shared.gui_items.customization.C11nStyleProgressData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new C11nStyleProgressData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.C11nStyleProgressData", 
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

### gui.shared.gui_items.customization.C11nStyleProgressData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new C11nStyleProgressData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.C11nStyleProgressData", 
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

### gui.shared.gui_items.customization.C11nStyleProgressData.branch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.C11nStyleProgressData"
}

### gui.shared.gui_items.customization.C11nStyleProgressData.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.C11nStyleProgressData"
}

### gui.shared.gui_items.customization.C11nStyleProgressData.styleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.C11nStyleProgressData"
}

### gui.shared.gui_items.customization.CustomizationTooltipContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CustomizationTooltipContext(itemCD, vehicleIntCD, showInventoryBlock, level, showOnlyProgressBlock, skipQuestValidation, context)

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "context", 
    "itemCD", 
    "level", 
    "showInventoryBlock", 
    "showOnlyProgressBlock", 
    "skipQuestValidation", 
    "vehicleIntCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.gui_items.customization.CustomizationTooltipContext._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.CustomizationTooltipContext", 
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

### gui.shared.gui_items.customization.CustomizationTooltipContext._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CustomizationTooltipContext object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.CustomizationTooltipContext", 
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

### gui.shared.gui_items.customization.CustomizationTooltipContext._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CustomizationTooltipContext object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.CustomizationTooltipContext", 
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

### gui.shared.gui_items.customization.CustomizationTooltipContext.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.CustomizationTooltipContext"
}

### gui.shared.gui_items.customization.CustomizationTooltipContext.itemCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.CustomizationTooltipContext"
}

### gui.shared.gui_items.customization.CustomizationTooltipContext.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.CustomizationTooltipContext"
}

### gui.shared.gui_items.customization.CustomizationTooltipContext.showInventoryBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.CustomizationTooltipContext"
}

### gui.shared.gui_items.customization.CustomizationTooltipContext.showOnlyProgressBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.CustomizationTooltipContext"
}

### gui.shared.gui_items.customization.CustomizationTooltipContext.skipQuestValidation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.CustomizationTooltipContext"
}

### gui.shared.gui_items.customization.CustomizationTooltipContext.vehicleIntCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.CustomizationTooltipContext"
}

### gui.shared.gui_items.customization.ProjectionDecalDirectionTags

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

### gui.shared.gui_items.customization.directionByTag

- Kind: function
- Signature: (tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/__init__.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.first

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

### gui.shared.gui_items.customization.isNeedToMirrorProjectionDecal

- Kind: function
- Signature: (item, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "item", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/__init__.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.namedtuple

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

- gui.shared.gui_items.customization.C11nStyleProgressData — DECLARES_METHOD → gui.shared.gui_items.customization.C11nStyleProgressData._asdict (Runtime class dictionary)
- gui.shared.gui_items.customization.C11nStyleProgressData — DECLARES_METHOD → gui.shared.gui_items.customization.C11nStyleProgressData._make (Runtime class dictionary)
- gui.shared.gui_items.customization.C11nStyleProgressData — DECLARES_METHOD → gui.shared.gui_items.customization.C11nStyleProgressData._replace (Runtime class dictionary)
- gui.shared.gui_items.customization.C11nStyleProgressData — DECLARES_PROPERTY → gui.shared.gui_items.customization.C11nStyleProgressData.branch (Runtime property descriptor)
- gui.shared.gui_items.customization.C11nStyleProgressData — DECLARES_PROPERTY → gui.shared.gui_items.customization.C11nStyleProgressData.level (Runtime property descriptor)
- gui.shared.gui_items.customization.C11nStyleProgressData — DECLARES_PROPERTY → gui.shared.gui_items.customization.C11nStyleProgressData.styleID (Runtime property descriptor)
- gui.shared.gui_items.customization.C11nStyleProgressData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.customization.CustomizationTooltipContext — DECLARES_METHOD → gui.shared.gui_items.customization.CustomizationTooltipContext._asdict (Runtime class dictionary)
- gui.shared.gui_items.customization.CustomizationTooltipContext — DECLARES_METHOD → gui.shared.gui_items.customization.CustomizationTooltipContext._make (Runtime class dictionary)
- gui.shared.gui_items.customization.CustomizationTooltipContext — DECLARES_METHOD → gui.shared.gui_items.customization.CustomizationTooltipContext._replace (Runtime class dictionary)
- gui.shared.gui_items.customization.CustomizationTooltipContext — DECLARES_PROPERTY → gui.shared.gui_items.customization.CustomizationTooltipContext.context (Runtime property descriptor)
- gui.shared.gui_items.customization.CustomizationTooltipContext — DECLARES_PROPERTY → gui.shared.gui_items.customization.CustomizationTooltipContext.itemCD (Runtime property descriptor)
- gui.shared.gui_items.customization.CustomizationTooltipContext — DECLARES_PROPERTY → gui.shared.gui_items.customization.CustomizationTooltipContext.level (Runtime property descriptor)
- gui.shared.gui_items.customization.CustomizationTooltipContext — DECLARES_PROPERTY → gui.shared.gui_items.customization.CustomizationTooltipContext.showInventoryBlock (Runtime property descriptor)
- gui.shared.gui_items.customization.CustomizationTooltipContext — DECLARES_PROPERTY → gui.shared.gui_items.customization.CustomizationTooltipContext.showOnlyProgressBlock (Runtime property descriptor)
- gui.shared.gui_items.customization.CustomizationTooltipContext — DECLARES_PROPERTY → gui.shared.gui_items.customization.CustomizationTooltipContext.skipQuestValidation (Runtime property descriptor)
- gui.shared.gui_items.customization.CustomizationTooltipContext — DECLARES_PROPERTY → gui.shared.gui_items.customization.CustomizationTooltipContext.vehicleIntCD (Runtime property descriptor)
- gui.shared.gui_items.customization.CustomizationTooltipContext — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.customization.ProjectionDecalDirectionTags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization — IMPORTS → gui.shared.gui_items.customization.c11n_items (Runtime module namespace reference)
- gui.shared.gui_items.customization — IMPORTS → gui.shared.gui_items.customization.slots (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:44:58Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 21 relationships.
