# grinch_common.cgf.common_components runtime API

- Module: grinch_common.cgf.common_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:48Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### grinch_common.cgf.common_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "GrinchTeamComponent", 
    "GrinchVulnerabilityConfigComponent", 
    "OnLinkedDisappearPrefabSpawner", 
    "absolute_import", 
    "registerComponent"
  ]
}

### grinch_common.cgf.common_components.ComponentProperty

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

### grinch_common.cgf.common_components.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.common_components.ComponentProperty"
}

### grinch_common.cgf.common_components.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.common_components.ComponentProperty"
}

### grinch_common.cgf.common_components.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.common_components.ComponentProperty"
}

### grinch_common.cgf.common_components.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.common_components.ComponentProperty"
}

### grinch_common.cgf.common_components.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.common_components.ComponentProperty"
}

### grinch_common.cgf.common_components.GrinchTeamComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "team"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.common_components.GrinchVulnerabilityConfigComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "activationDelay", 
    "blockers", 
    "category", 
    "debuffDuration", 
    "domain", 
    "editorTitle", 
    "ownerId", 
    "receivedDamageFactor", 
    "startingDamage", 
    "team"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.common_components.OnLinkedDisappearPrefabSpawner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "linkedComponent", 
    "prefab", 
    "useTransform"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.common_components.registerComponent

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

- grinch_common.cgf.common_components.ComponentProperty — DECLARES_METHOD → grinch_common.cgf.common_components.ComponentProperty.applyIndex (Runtime class dictionary)
- grinch_common.cgf.common_components.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.common_components.ComponentProperty.index (Runtime property descriptor)
- grinch_common.cgf.common_components.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.common_components.ComponentProperty.metadata (Runtime property descriptor)
- grinch_common.cgf.common_components.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.common_components.ComponentProperty.name (Runtime property descriptor)
- grinch_common.cgf.common_components.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.common_components.ComponentProperty.ownerName (Runtime property descriptor)
- grinch_common.cgf.common_components.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.common_components.GrinchTeamComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.common_components.GrinchVulnerabilityConfigComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.common_components.OnLinkedDisappearPrefabSpawner — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.common_components — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:16Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
