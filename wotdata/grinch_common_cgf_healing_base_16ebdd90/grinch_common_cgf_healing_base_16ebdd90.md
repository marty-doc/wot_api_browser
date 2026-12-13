# grinch_common.cgf.healing_base runtime API

- Module: grinch_common.cgf.healing_base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:48Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### grinch_common.cgf.healing_base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "GrinchHealingBaseComponent", 
    "IsAtHealBaseComponent", 
    "Triggers", 
    "absolute_import", 
    "registerComponent"
  ]
}

### grinch_common.cgf.healing_base.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.healing_base.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.healing_base.ComponentProperty"
}

### grinch_common.cgf.healing_base.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.healing_base.ComponentProperty"
}

### grinch_common.cgf.healing_base.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.healing_base.ComponentProperty"
}

### grinch_common.cgf.healing_base.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.healing_base.ComponentProperty"
}

### grinch_common.cgf.healing_base.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.healing_base.ComponentProperty"
}

### grinch_common.cgf.healing_base.GrinchHealingBaseComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.healing_base.IsAtHealBaseComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.healing_base.registerComponent

- Kind: function
- Signature: (cls)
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

- grinch_common.cgf.healing_base.ComponentProperty — DECLARES_METHOD → grinch_common.cgf.healing_base.ComponentProperty.applyIndex (Runtime class dictionary)
- grinch_common.cgf.healing_base.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.healing_base.ComponentProperty.index (Runtime property descriptor)
- grinch_common.cgf.healing_base.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.healing_base.ComponentProperty.metadata (Runtime property descriptor)
- grinch_common.cgf.healing_base.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.healing_base.ComponentProperty.name (Runtime property descriptor)
- grinch_common.cgf.healing_base.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.healing_base.ComponentProperty.ownerName (Runtime property descriptor)
- grinch_common.cgf.healing_base.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.healing_base.GrinchHealingBaseComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.healing_base.IsAtHealBaseComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.healing_base — IMPORTS → CGF (Runtime module namespace reference)
- grinch_common.cgf.healing_base — IMPORTS → Triggers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:17Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 10 relationships.
