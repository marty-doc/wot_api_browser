# grinch.cgf.utils runtime API

- Module: grinch.cgf.utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:30Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### grinch.cgf.utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "BigWorld", 
    "CGF", 
    "EntityGOSync", 
    "IS_CLIENT", 
    "_grinchPredicate", 
    "absolute_import", 
    "bonusCapsPredicate", 
    "dependency", 
    "getCmpByTypeInTopMostParent", 
    "getDerivedUUID", 
    "getVehicleFromGO", 
    "makeComponentOnParamsPredicate", 
    "zlib"
  ]
}

### grinch.cgf.utils.ARENA_BONUS_TYPE_CAPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "GRINCH", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "arena_bonus_type_caps.ARENA_BONUS_TYPE_CAPS", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.cgf.utils.EntityGOSync

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "entity"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### grinch.cgf.utils.EntityGOSync.entity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.utils.EntityGOSync"
}

### grinch.cgf.utils.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### grinch.cgf.utils._grinchPredicate

- Kind: function
- Signature: (spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.cgf.utils.bonusCapsPredicate

- Kind: function
- Signature: (caps, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.cgf.utils.getCmpByTypeInTopMostParent

- Kind: function
- Signature: (spaceID, gameObject, clazz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.cgf.utils.getDerivedUUID

- Kind: function
- Signature: (baseUUID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.cgf.utils.getVehicleFromGO

- Kind: function
- Signature: (spaceID, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.cgf.utils.makeComponentOnParamsPredicate

- Kind: function
- Signature: (bonusCap, disabledPerformanceGroup)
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

- grinch.cgf.utils.ARENA_BONUS_TYPE_CAPS — INHERITS → arena_bonus_type_caps.ARENA_BONUS_TYPE_CAPS (Runtime class __bases__)
- grinch.cgf.utils.ARENA_BONUS_TYPE_CAPS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.cgf.utils.EntityGOSync — DECLARES_PROPERTY → grinch.cgf.utils.EntityGOSync.entity (Runtime property descriptor)
- grinch.cgf.utils.EntityGOSync — INHERITS → CGF.IComponent (Runtime class __bases__)
- grinch.cgf.utils — IMPORTS → BigWorld (Runtime module namespace reference)
- grinch.cgf.utils — IMPORTS → CGF (Runtime module namespace reference)
- grinch.cgf.utils — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch.cgf.utils — IMPORTS → zlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:54Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 8 relationships.
