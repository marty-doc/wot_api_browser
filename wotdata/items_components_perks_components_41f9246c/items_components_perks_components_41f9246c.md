# items.components.perks_components runtime API

- Module: items.components.perks_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:06Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### items.components.perks_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "Perk", 
    "PerkArgument", 
    "PerkMasks", 
    "PerkTags", 
    "PerksCashe", 
    "SoftException", 
    "absolute_import", 
    "convertPerksDictToList", 
    "convertPerksListToDict", 
    "namedtuple", 
    "packPerk", 
    "reduce", 
    "typing", 
    "unpackPerk", 
    "viewitems", 
    "xrange"
  ]
}

### items.components.perks_components.Perk

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "defaultBlockSettings", 
    "flags", 
    "getArgBonusByLevel", 
    "id", 
    "isAutoperk"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.perks_components.Perk.getArgBonusByLevel

- Kind: method
- Signature: (self, argName, perkLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.perks_components.Perk", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "argName", 
      "perkLevel"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/items/components/perks_components.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.perks_components.Perk.isAutoperk

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.perks_components.Perk"
}

### items.components.perks_components.PerkArgument

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PerkArgument(value, postValues)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "postValues", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.perks_components.PerkArgument._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.perks_components.PerkArgument", 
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

### items.components.perks_components.PerkArgument._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PerkArgument object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.perks_components.PerkArgument", 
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

### items.components.perks_components.PerkArgument._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PerkArgument object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.perks_components.PerkArgument", 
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

### items.components.perks_components.PerkArgument.postValues

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.perks_components.PerkArgument"
}

### items.components.perks_components.PerkArgument.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.perks_components.PerkArgument"
}

### items.components.perks_components.PerkMasks

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "PERK_ID_MASK", 
    "PERK_LEVEL_MASK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.perks_components.PerkTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AUTOPERK", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.perks_components.PerkTags.pack

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.perks_components.PerkTags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/items/components/perks_constants.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.perks_components.PerksCashe

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "validatePerk"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### items.components.perks_components.PerksCashe.validatePerk

- Kind: method
- Signature: (self, perkID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.perks_components.PerksCashe", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "perkID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/perks_components.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.perks_components.SoftException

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

### items.components.perks_components.convertPerksDictToList

- Kind: function
- Signature: (perksDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "perksDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/perks_components.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.perks_components.convertPerksListToDict

- Kind: function
- Signature: (perksList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "perksList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/items/components/perks_components.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.perks_components.namedtuple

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

### items.components.perks_components.packPerk

- Kind: function
- Signature: (perkID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "perkID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/perks_components.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.perks_components.reduce

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

reduce(function, sequence[, initial]) -> value

Apply a function of two arguments cumulatively to the items of a sequence,
from left to right, so as to reduce the sequence to a single value.
For example, reduce(lambda x, y: x+y, [1, 2, 3, 4, 5]) calculates
((((1+2)+3)+4)+5).  If initial is present, it is placed before the items
of the sequence in the calculation, and serves as a default when the
sequence is empty.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "reduce(function, sequence[, initial]) -> value\n\nApply a function of two arguments cumulatively to the items of a sequence,\nfrom left to right, so as to reduce the sequence to a single value.\nFor example, reduce(lambda x, y: x+y, [1, 2, 3, 4, 5]) calculates\n((((1+2)+3)+4)+5).  If initial is present, it is placed before the items\nof the sequence in the calculation, and serves as a default when the\nsequence is empty.", 
    "kind": "native_callable"
  }
}

### items.components.perks_components.unpackPerk

- Kind: function
- Signature: (val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "val"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/perks_components.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.perks_components.viewitems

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

### items.components.perks_components.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- items.components.perks_components.PerkArgument — DECLARES_METHOD → items.components.perks_components.PerkArgument._asdict (Runtime class dictionary)
- items.components.perks_components.PerkArgument — DECLARES_METHOD → items.components.perks_components.PerkArgument._make (Runtime class dictionary)
- items.components.perks_components.PerkArgument — DECLARES_METHOD → items.components.perks_components.PerkArgument._replace (Runtime class dictionary)
- items.components.perks_components.PerkArgument — DECLARES_PROPERTY → items.components.perks_components.PerkArgument.postValues (Runtime property descriptor)
- items.components.perks_components.PerkArgument — DECLARES_PROPERTY → items.components.perks_components.PerkArgument.value (Runtime property descriptor)
- items.components.perks_components.PerkArgument — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.perks_components.PerkMasks — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.perks_components.PerkTags — DECLARES_METHOD → items.components.perks_components.PerkTags.pack (Runtime class dictionary)
- items.components.perks_components.PerkTags — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.perks_components.PerksCashe — DECLARES_METHOD → items.components.perks_components.PerksCashe.validatePerk (Runtime class dictionary)
- items.components.perks_components.PerksCashe — INHERITS → __builtin__.dict (Runtime class __bases__)
- items.components.perks_components.Perk — DECLARES_METHOD → items.components.perks_components.Perk.getArgBonusByLevel (Runtime class dictionary)
- items.components.perks_components.Perk — DECLARES_PROPERTY → items.components.perks_components.Perk.isAutoperk (Runtime property descriptor)
- items.components.perks_components.Perk — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.perks_components.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- items.components.perks_components.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.perks_components — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:06Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 17 relationships.
