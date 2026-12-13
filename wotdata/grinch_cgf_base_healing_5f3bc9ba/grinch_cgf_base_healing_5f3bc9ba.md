# grinch.cgf.base_healing runtime API

- Module: grinch.cgf.base_healing
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:52Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### grinch.cgf.base_healing

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "ComponentProperty", 
    "GenericComponents", 
    "GrinchBaseHealingComponent", 
    "GrinchBaseHealingSystem", 
    "_logger", 
    "absolute_import", 
    "getVehicleFromGO", 
    "logging", 
    "registerComponent", 
    "typing"
  ]
}

### grinch.cgf.base_healing.ComponentProperty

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

### grinch.cgf.base_healing.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.base_healing.ComponentProperty"
}

### grinch.cgf.base_healing.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.base_healing.ComponentProperty"
}

### grinch.cgf.base_healing.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.base_healing.ComponentProperty"
}

### grinch.cgf.base_healing.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.base_healing.ComponentProperty"
}

### grinch.cgf.base_healing.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.base_healing.ComponentProperty"
}

### grinch.cgf.base_healing.GrinchBaseHealingComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "animator", 
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.cgf.base_healing.GrinchBaseHealingSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AnimatorAccess", 
    "HealingAccess", 
    "HealingActivated", 
    "HealingRemoved", 
    "Reactions", 
    "_onHealthChanged", 
    "_updateVisual", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### grinch.cgf.base_healing.GrinchBaseHealingSystem._onHealthChanged

- Kind: method
- Signature: (self, vehicleID, attackerID, deltaHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.base_healing.GrinchBaseHealingSystem"
}

### grinch.cgf.base_healing.GrinchBaseHealingSystem._updateVisual

- Kind: method
- Signature: (self, healComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.base_healing.GrinchBaseHealingSystem"
}

### grinch.cgf.base_healing.GrinchBaseHealingSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.base_healing.GrinchBaseHealingSystem"
}

### grinch.cgf.base_healing.GrinchBaseHealingSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.base_healing.GrinchBaseHealingSystem"
}

### grinch.cgf.base_healing.GrinchBaseHealingSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.base_healing.GrinchBaseHealingSystem"
}

### grinch.cgf.base_healing._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### grinch.cgf.base_healing.getVehicleFromGO

- Kind: function
- Signature: (spaceID, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.cgf.base_healing.registerComponent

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

- grinch.cgf.base_healing.ComponentProperty — DECLARES_METHOD → grinch.cgf.base_healing.ComponentProperty.applyIndex (Runtime class dictionary)
- grinch.cgf.base_healing.ComponentProperty — DECLARES_PROPERTY → grinch.cgf.base_healing.ComponentProperty.index (Runtime property descriptor)
- grinch.cgf.base_healing.ComponentProperty — DECLARES_PROPERTY → grinch.cgf.base_healing.ComponentProperty.metadata (Runtime property descriptor)
- grinch.cgf.base_healing.ComponentProperty — DECLARES_PROPERTY → grinch.cgf.base_healing.ComponentProperty.name (Runtime property descriptor)
- grinch.cgf.base_healing.ComponentProperty — DECLARES_PROPERTY → grinch.cgf.base_healing.ComponentProperty.ownerName (Runtime property descriptor)
- grinch.cgf.base_healing.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.base_healing.GrinchBaseHealingComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.base_healing.GrinchBaseHealingSystem — DECLARES_METHOD → grinch.cgf.base_healing.GrinchBaseHealingSystem._onHealthChanged (Runtime class dictionary)
- grinch.cgf.base_healing.GrinchBaseHealingSystem — DECLARES_METHOD → grinch.cgf.base_healing.GrinchBaseHealingSystem._updateVisual (Runtime class dictionary)
- grinch.cgf.base_healing.GrinchBaseHealingSystem — DECLARES_METHOD → grinch.cgf.base_healing.GrinchBaseHealingSystem.onMappingLoaded (Runtime class dictionary)
- grinch.cgf.base_healing.GrinchBaseHealingSystem — DECLARES_METHOD → grinch.cgf.base_healing.GrinchBaseHealingSystem.onMappingUnloaded (Runtime class dictionary)
- grinch.cgf.base_healing.GrinchBaseHealingSystem — DECLARES_METHOD → grinch.cgf.base_healing.GrinchBaseHealingSystem.update (Runtime class dictionary)
- grinch.cgf.base_healing.GrinchBaseHealingSystem — INHERITS → CGF.System (Runtime class __bases__)
- grinch.cgf.base_healing — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- grinch.cgf.base_healing — IMPORTS → BigWorld (Runtime module namespace reference)
- grinch.cgf.base_healing — IMPORTS → CGF (Runtime module namespace reference)
- grinch.cgf.base_healing — IMPORTS → GenericComponents (Runtime module namespace reference)
- grinch.cgf.base_healing — IMPORTS → logging (Runtime module namespace reference)
- grinch.cgf.base_healing — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:52Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 19 relationships.
