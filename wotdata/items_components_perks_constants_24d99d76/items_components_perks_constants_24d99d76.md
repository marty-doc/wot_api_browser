# items.components.perks_constants runtime API

- Module: items.components.perks_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:43Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### items.components.perks_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "PERKS_XML_FILE", 
    "PERK_BONUS_VALUE_PRECISION", 
    "POINT_BLAST_DISTANCE", 
    "PerkIDs", 
    "PerkMasks", 
    "PerkState", 
    "PerkTags", 
    "SKIP_SE_PERKS", 
    "StubPerkIDs", 
    "absolute_import", 
    "reduce", 
    "typing"
  ]
}

### items.components.perks_constants.PERKS_XML_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.components.perks_constants.PERK_BONUS_VALUE_PRECISION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.perks_constants.POINT_BLAST_DISTANCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.perks_constants.PerkIDs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "LOADER_INTUITION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.perks_constants.PerkMasks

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

### items.components.perks_constants.PerkState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIVE", 
    "INACTIVE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.perks_constants.PerkTags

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

### items.components.perks_constants.PerkTags.pack

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.perks_constants.PerkTags"
}

### items.components.perks_constants.StubPerkIDs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "COMMANDER_TUTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.perks_constants.reduce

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- items.components.perks_constants.PerkIDs — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.perks_constants.PerkMasks — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.perks_constants.PerkState — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.perks_constants.PerkTags — DECLARES_METHOD → items.components.perks_constants.PerkTags.pack (Runtime class dictionary)
- items.components.perks_constants.PerkTags — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.perks_constants.StubPerkIDs — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.perks_constants — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:43Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 7 relationships.
