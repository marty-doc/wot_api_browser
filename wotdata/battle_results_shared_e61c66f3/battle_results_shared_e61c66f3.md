# battle_results_shared runtime API

- Module: battle_results_shared
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:33Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### battle_results_shared

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "AVATAR_PRIVATE_STATS", 
    "AVATAR_PRIVATE_STATS_INDICES", 
    "PREMIUM_TYPE", 
    "PREM_BONUS_TYPES", 
    "UNIT_CLAN_MEMBERSHIP", 
    "VEH_INTERACTION_DETAILS", 
    "VEH_INTERACTION_DETAILS_INDICES", 
    "VEH_INTERACTION_DETAILS_INIT_VALUES", 
    "VEH_INTERACTION_DETAILS_LAYOUT", 
    "VEH_INTERACTION_DETAILS_MAX_VALUES", 
    "VEH_INTERACTION_DETAILS_NAMES", 
    "VEH_INTERACTION_DETAILS_TYPES", 
    "VEH_INTERACTIVE_STATS", 
    "VEH_INTERACTIVE_STATS_INDICES", 
    "VehicleInteractionDetails", 
    "_PREM_TYPE_TO_FACTOR100_NAMES", 
    "_VehicleInteractionDetailsItem", 
    "absolute_import", 
    "dictToList", 
    "listToDict", 
    "struct", 
    "viewitems", 
    "x", 
    "xrange", 
    "zip"
  ]
}

### battle_results_shared.PREMIUM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AFFECTING_TYPES", 
    "AFFECTING_TYPES_SET", 
    "ANY", 
    "BASIC", 
    "NONE", 
    "PLUS", 
    "TYPES_SORTED", 
    "VIP", 
    "activePremium", 
    "initialData"
  ], 
  "bases": []
}

### battle_results_shared.PREMIUM_TYPE.activePremium

- Kind: method
- Signature: (cls, premMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results_shared.PREMIUM_TYPE"
}

### battle_results_shared.PREMIUM_TYPE.initialData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results_shared.PREMIUM_TYPE"
}

### battle_results_shared.PREM_BONUS_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREDITS", 
    "DYN_CURRENCIES", 
    "TMEN_XP", 
    "XP"
  ], 
  "bases": []
}

### battle_results_shared.UNIT_CLAN_MEMBERSHIP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ANY", 
    "NONE", 
    "SAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_results_shared.VEH_INTERACTION_DETAILS_LAYOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_results_shared.VehicleInteractionDetails

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "fromPacked", 
    "pack", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_results_shared.VehicleInteractionDetails.fromPacked

- Kind: method
- Signature: (packed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results_shared.VehicleInteractionDetails"
}

### battle_results_shared.VehicleInteractionDetails.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results_shared.VehicleInteractionDetails"
}

### battle_results_shared.VehicleInteractionDetails.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results_shared.VehicleInteractionDetails"
}

### battle_results_shared._VehicleInteractionDetailsItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_VehicleInteractionDetailsItem__fmt2py"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_results_shared._VehicleInteractionDetailsItem._VehicleInteractionDetailsItem__fmt2py

- Kind: method
- Signature: (format)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results_shared._VehicleInteractionDetailsItem"
}

### battle_results_shared.dictToList

- Kind: function
- Signature: (indices, d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_results_shared.listToDict

- Kind: function
- Signature: (names, l)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_results_shared.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_results_shared.xrange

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

### battle_results_shared.zip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_results_shared.PREMIUM_TYPE — DECLARES_METHOD → battle_results_shared.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- battle_results_shared.PREMIUM_TYPE — DECLARES_METHOD → battle_results_shared.PREMIUM_TYPE.initialData (Runtime class dictionary)
- battle_results_shared.UNIT_CLAN_MEMBERSHIP — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_results_shared.VehicleInteractionDetails — DECLARES_METHOD → battle_results_shared.VehicleInteractionDetails.fromPacked (Runtime class dictionary)
- battle_results_shared.VehicleInteractionDetails — DECLARES_METHOD → battle_results_shared.VehicleInteractionDetails.pack (Runtime class dictionary)
- battle_results_shared.VehicleInteractionDetails — DECLARES_METHOD → battle_results_shared.VehicleInteractionDetails.toDict (Runtime class dictionary)
- battle_results_shared.VehicleInteractionDetails — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_results_shared._VehicleInteractionDetailsItem — DECLARES_METHOD → battle_results_shared._VehicleInteractionDetailsItem._VehicleInteractionDetailsItem__fmt2py (Runtime class dictionary)
- battle_results_shared._VehicleInteractionDetailsItem — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_results_shared.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_results_shared.zip — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_results_shared — IMPORTS → struct (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:49Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 12 relationships.
