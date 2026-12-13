# items.components.perks_components runtime API

- Module: items.components.perks_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:43Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### items.components.perks_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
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
  "attribute_count": 9, 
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
  "owner_class": "items.components.perks_components.Perk"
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
  "attribute_count": 14, 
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
  "owner_class": "items.components.perks_components.PerkArgument"
}

### items.components.perks_components.PerkArgument._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PerkArgument object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.perks_components.PerkArgument"
}

### items.components.perks_components.PerkArgument._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PerkArgument object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.perks_components.PerkArgument"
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
  "attribute_count": 6, 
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
  "attribute_count": 6, 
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
  "owner_class": "items.components.perks_components.PerkTags"
}

### items.components.perks_components.PerksCashe

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "items.components.perks_components.PerksCashe"
}

### items.components.perks_components.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "callable": true
}

### items.components.perks_components.convertPerksListToDict

- Kind: function
- Signature: (perksList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.components.perks_components.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.components.perks_components.packPerk

- Kind: function
- Signature: (perkID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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
  "callable": true
}

### items.components.perks_components.unpackPerk

- Kind: function
- Signature: (val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.components.perks_components.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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
  "attribute_count": 9, 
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

- 2026-12-13T12:32:43Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 17 relationships.
