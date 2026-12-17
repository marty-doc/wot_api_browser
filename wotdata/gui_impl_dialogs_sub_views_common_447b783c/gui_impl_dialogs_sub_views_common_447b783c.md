# gui.impl.dialogs.sub_views.common runtime API

- Module: gui.impl.dialogs.sub_views.common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:10:17Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### gui.impl.dialogs.sub_views.common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "IconSetData", 
    "ImageSubstitution", 
    "List", 
    "NamedTuple", 
    "Optional", 
    "absolute_import", 
    "simple_text", 
    "single_price"
  ]
}

### gui.impl.dialogs.sub_views.common.IconSetData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

IconSetData(iconRes, label, imageSubstitutions)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "iconRes", 
    "imageSubstitutions", 
    "label"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.dialogs.sub_views.common.IconSetData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.IconSetData", 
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

### gui.impl.dialogs.sub_views.common.IconSetData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new IconSetData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.IconSetData", 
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

### gui.impl.dialogs.sub_views.common.IconSetData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new IconSetData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.IconSetData", 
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

### gui.impl.dialogs.sub_views.common.IconSetData.iconRes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.common.IconSetData"
}

### gui.impl.dialogs.sub_views.common.IconSetData.imageSubstitutions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.common.IconSetData"
}

### gui.impl.dialogs.sub_views.common.IconSetData.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.common.IconSetData"
}

### gui.impl.dialogs.sub_views.common.ImageSubstitution

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ImageSubstitution(resourceID, placeholder, marginTop, marginRight, marginBottom, marginLeft)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "marginBottom", 
    "marginLeft", 
    "marginRight", 
    "marginTop", 
    "placeholder", 
    "resourceID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.dialogs.sub_views.common.ImageSubstitution._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.ImageSubstitution", 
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

### gui.impl.dialogs.sub_views.common.ImageSubstitution._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ImageSubstitution object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.ImageSubstitution", 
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

### gui.impl.dialogs.sub_views.common.ImageSubstitution._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ImageSubstitution object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.ImageSubstitution", 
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

### gui.impl.dialogs.sub_views.common.ImageSubstitution.marginBottom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.common.ImageSubstitution"
}

### gui.impl.dialogs.sub_views.common.ImageSubstitution.marginLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.common.ImageSubstitution"
}

### gui.impl.dialogs.sub_views.common.ImageSubstitution.marginRight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.common.ImageSubstitution"
}

### gui.impl.dialogs.sub_views.common.ImageSubstitution.marginTop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.common.ImageSubstitution"
}

### gui.impl.dialogs.sub_views.common.ImageSubstitution.placeholder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.common.ImageSubstitution"
}

### gui.impl.dialogs.sub_views.common.ImageSubstitution.resourceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.common.ImageSubstitution"
}

### gui.impl.dialogs.sub_views.common.List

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

### gui.impl.dialogs.sub_views.common.NamedTuple

- Kind: function
- Signature: (typename, fields)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "typename", 
      "fields"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.dialogs.sub_views.common.IconSetData — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.IconSetData._asdict (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.IconSetData — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.IconSetData._make (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.IconSetData — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.IconSetData._replace (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.IconSetData — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.common.IconSetData.iconRes (Runtime property descriptor)
- gui.impl.dialogs.sub_views.common.IconSetData — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.common.IconSetData.imageSubstitutions (Runtime property descriptor)
- gui.impl.dialogs.sub_views.common.IconSetData — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.common.IconSetData.label (Runtime property descriptor)
- gui.impl.dialogs.sub_views.common.IconSetData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.dialogs.sub_views.common.ImageSubstitution — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.ImageSubstitution._asdict (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.ImageSubstitution — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.ImageSubstitution._make (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.ImageSubstitution — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.ImageSubstitution._replace (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.ImageSubstitution — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.common.ImageSubstitution.marginBottom (Runtime property descriptor)
- gui.impl.dialogs.sub_views.common.ImageSubstitution — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.common.ImageSubstitution.marginLeft (Runtime property descriptor)
- gui.impl.dialogs.sub_views.common.ImageSubstitution — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.common.ImageSubstitution.marginRight (Runtime property descriptor)
- gui.impl.dialogs.sub_views.common.ImageSubstitution — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.common.ImageSubstitution.marginTop (Runtime property descriptor)
- gui.impl.dialogs.sub_views.common.ImageSubstitution — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.common.ImageSubstitution.placeholder (Runtime property descriptor)
- gui.impl.dialogs.sub_views.common.ImageSubstitution — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.common.ImageSubstitution.resourceID (Runtime property descriptor)
- gui.impl.dialogs.sub_views.common.ImageSubstitution — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.dialogs.sub_views.common.List — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.impl.dialogs.sub_views.common.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- gui.impl.dialogs.sub_views.common — IMPORTS → gui.impl.dialogs.sub_views.common.simple_text (Runtime module namespace reference)
- gui.impl.dialogs.sub_views.common — IMPORTS → gui.impl.dialogs.sub_views.common.single_price (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:10:17Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 21 relationships.
