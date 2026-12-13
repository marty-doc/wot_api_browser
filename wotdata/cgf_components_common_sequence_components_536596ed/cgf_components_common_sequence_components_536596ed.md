# cgf_components_common.sequence_components runtime API

- Module: cgf_components_common.sequence_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:30Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### cgf_components_common.sequence_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "OnAppearPrefabSpawnComponent", 
    "OnDisappearPrefabSpawnComponent", 
    "PrefabSpawnerSystem", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "registerComponent"
  ]
}

### cgf_components_common.sequence_components.ComponentProperty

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

### cgf_components_common.sequence_components.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components_common.sequence_components.ComponentProperty"
}

### cgf_components_common.sequence_components.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components_common.sequence_components.ComponentProperty"
}

### cgf_components_common.sequence_components.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components_common.sequence_components.ComponentProperty"
}

### cgf_components_common.sequence_components.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components_common.sequence_components.ComponentProperty"
}

### cgf_components_common.sequence_components.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components_common.sequence_components.ComponentProperty"
}

### cgf_components_common.sequence_components.OnAppearPrefabSpawnComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "prefab"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components_common.sequence_components.OnDisappearPrefabSpawnComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "prefab"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components_common.sequence_components.PrefabSpawnerSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "Reactions", 
    "SpawnerActivated", 
    "SpawnerDeactivated", 
    "_onLoaded", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components_common.sequence_components.PrefabSpawnerSystem._onLoaded

- Kind: method
- Signature: (objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components_common.sequence_components.PrefabSpawnerSystem"
}

### cgf_components_common.sequence_components.PrefabSpawnerSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components_common.sequence_components.PrefabSpawnerSystem"
}

### cgf_components_common.sequence_components.PrefabSpawnerSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components_common.sequence_components.PrefabSpawnerSystem"
}

### cgf_components_common.sequence_components.PrefabSpawnerSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components_common.sequence_components.PrefabSpawnerSystem"
}

### cgf_components_common.sequence_components.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components_common.sequence_components.registerComponent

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

- cgf_components_common.sequence_components.ComponentProperty — DECLARES_METHOD → cgf_components_common.sequence_components.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components_common.sequence_components.ComponentProperty — DECLARES_PROPERTY → cgf_components_common.sequence_components.ComponentProperty.index (Runtime property descriptor)
- cgf_components_common.sequence_components.ComponentProperty — DECLARES_PROPERTY → cgf_components_common.sequence_components.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components_common.sequence_components.ComponentProperty — DECLARES_PROPERTY → cgf_components_common.sequence_components.ComponentProperty.name (Runtime property descriptor)
- cgf_components_common.sequence_components.ComponentProperty — DECLARES_PROPERTY → cgf_components_common.sequence_components.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components_common.sequence_components.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.sequence_components.OnAppearPrefabSpawnComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.sequence_components.OnDisappearPrefabSpawnComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.sequence_components.PrefabSpawnerSystem — DECLARES_METHOD → cgf_components_common.sequence_components.PrefabSpawnerSystem._onLoaded (Runtime class dictionary)
- cgf_components_common.sequence_components.PrefabSpawnerSystem — DECLARES_METHOD → cgf_components_common.sequence_components.PrefabSpawnerSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components_common.sequence_components.PrefabSpawnerSystem — DECLARES_METHOD → cgf_components_common.sequence_components.PrefabSpawnerSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components_common.sequence_components.PrefabSpawnerSystem — DECLARES_METHOD → cgf_components_common.sequence_components.PrefabSpawnerSystem.update (Runtime class dictionary)
- cgf_components_common.sequence_components.PrefabSpawnerSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components_common.sequence_components — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:30Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 14 relationships.
