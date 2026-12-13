# cgf_components_common.cgf_common_module runtime API

- Module: cgf_components_common.cgf_common_module
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:30Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### cgf_components_common.cgf_common_module

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "CGF", 
    "CommonScriptsModule", 
    "CrestMovingSequenceParamsComponent", 
    "MaterialComponent", 
    "PrefabSpawnerSystem", 
    "RemoveOnDeathComponent", 
    "SpawnOnDeathComponent", 
    "StateSwitcherSystem", 
    "StationaryReloadSequenceParamsComponent", 
    "VehicleDamageLoggerComponent", 
    "VehicleDestroyingComponent", 
    "VehicleHealthObserverComponent", 
    "VehicleSequenceParamsAttachedComponent", 
    "absolute_import", 
    "registerModule"
  ]
}

### cgf_components_common.cgf_common_module.CommonScriptsModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "components", 
    "desc", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components_common.cgf_common_module.CrestMovingSequenceParamsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "sequence0PosLayer", 
    "sequence1PosLayer", 
    "sequence2PosLayer", 
    "sequence3PosLayer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components_common.cgf_common_module.MaterialComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "kind", 
    "materials"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components_common.cgf_common_module.PrefabSpawnerSystem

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

### cgf_components_common.cgf_common_module.PrefabSpawnerSystem._onLoaded

- Kind: method
- Signature: (objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components_common.cgf_common_module.PrefabSpawnerSystem"
}

### cgf_components_common.cgf_common_module.PrefabSpawnerSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components_common.cgf_common_module.PrefabSpawnerSystem"
}

### cgf_components_common.cgf_common_module.PrefabSpawnerSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components_common.cgf_common_module.PrefabSpawnerSystem"
}

### cgf_components_common.cgf_common_module.PrefabSpawnerSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components_common.cgf_common_module.PrefabSpawnerSystem"
}

### cgf_components_common.cgf_common_module.RemoveOnDeathComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "delay", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components_common.cgf_common_module.SpawnOnDeathComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "attachToGO", 
    "category", 
    "delay", 
    "domain", 
    "editorTitle", 
    "prefabPath"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components_common.cgf_common_module.StateSwitcherSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "GradationAccess", 
    "Reactions", 
    "StateAccess", 
    "StateActivated", 
    "StateDeactivated", 
    "_StateSwitcherSystem__onHealthChanged", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components_common.cgf_common_module.StateSwitcherSystem._StateSwitcherSystem__onHealthChanged

- Kind: method
- Signature: (self, go, old, health, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components_common.cgf_common_module.StateSwitcherSystem"
}

### cgf_components_common.cgf_common_module.StateSwitcherSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components_common.cgf_common_module.StateSwitcherSystem"
}

### cgf_components_common.cgf_common_module.StationaryReloadSequenceParamsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "sequenceFinishingLayer", 
    "sequencePreparingLayer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components_common.cgf_common_module.VehicleDamageLoggerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components_common.cgf_common_module.VehicleDestroyingComponent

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

### cgf_components_common.cgf_common_module.VehicleHealthObserverComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "state"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components_common.cgf_common_module.VehicleSequenceParamsAttachedComponent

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

### cgf_components_common.cgf_common_module.registerModule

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

- cgf_components_common.cgf_common_module.CommonScriptsModule — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.cgf_common_module.CrestMovingSequenceParamsComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.cgf_common_module.MaterialComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.cgf_common_module.PrefabSpawnerSystem — DECLARES_METHOD → cgf_components_common.cgf_common_module.PrefabSpawnerSystem._onLoaded (Runtime class dictionary)
- cgf_components_common.cgf_common_module.PrefabSpawnerSystem — DECLARES_METHOD → cgf_components_common.cgf_common_module.PrefabSpawnerSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components_common.cgf_common_module.PrefabSpawnerSystem — DECLARES_METHOD → cgf_components_common.cgf_common_module.PrefabSpawnerSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components_common.cgf_common_module.PrefabSpawnerSystem — DECLARES_METHOD → cgf_components_common.cgf_common_module.PrefabSpawnerSystem.update (Runtime class dictionary)
- cgf_components_common.cgf_common_module.PrefabSpawnerSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components_common.cgf_common_module.RemoveOnDeathComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.cgf_common_module.SpawnOnDeathComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.cgf_common_module.StateSwitcherSystem — DECLARES_METHOD → cgf_components_common.cgf_common_module.StateSwitcherSystem._StateSwitcherSystem__onHealthChanged (Runtime class dictionary)
- cgf_components_common.cgf_common_module.StateSwitcherSystem — DECLARES_METHOD → cgf_components_common.cgf_common_module.StateSwitcherSystem.update (Runtime class dictionary)
- cgf_components_common.cgf_common_module.StateSwitcherSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components_common.cgf_common_module.StationaryReloadSequenceParamsComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.cgf_common_module.VehicleDamageLoggerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.cgf_common_module.VehicleDestroyingComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.cgf_common_module.VehicleHealthObserverComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.cgf_common_module.VehicleSequenceParamsAttachedComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.cgf_common_module — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:30Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 19 relationships.
