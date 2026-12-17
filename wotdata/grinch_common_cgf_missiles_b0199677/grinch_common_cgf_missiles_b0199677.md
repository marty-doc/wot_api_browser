# grinch_common.cgf.missiles runtime API

- Module: grinch_common.cgf.missiles
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:56Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### grinch_common.cgf.missiles

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "CGF", 
    "CHASED_BY_MISSILE_COMPONENT_NAME", 
    "ComponentProperty", 
    "ExplosionAreaTriggerComponent", 
    "GrinchMissileCollisionComponent", 
    "GrinchMissileLauncherComponent", 
    "GrinchMissileLauncherStateComponent", 
    "GrinchTrackerComponent", 
    "HomingMovementComponent", 
    "LAUNCHER_CONTROLLER_COMPONENT_NAME", 
    "MissileLauncherStatuses", 
    "MissilePivotPoint", 
    "OnLinkedDisappearPrefabSpawner", 
    "OnMissileDisappearComponent", 
    "TRACKING_COMPONENT_NAME", 
    "Triggers", 
    "absolute_import", 
    "registerComponent"
  ]
}

### grinch_common.cgf.missiles.CHASED_BY_MISSILE_COMPONENT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_common.cgf.missiles.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### grinch_common.cgf.missiles.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.missiles.ComponentProperty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shift"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.missiles.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.missiles.ComponentProperty"
}

### grinch_common.cgf.missiles.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.missiles.ComponentProperty"
}

### grinch_common.cgf.missiles.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.missiles.ComponentProperty"
}

### grinch_common.cgf.missiles.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.missiles.ComponentProperty"
}

### grinch_common.cgf.missiles.ExplosionAreaTriggerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "maxDamage", 
    "maxDamageRange", 
    "minDamage", 
    "ownerID", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.missiles.GrinchMissileCollisionComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.missiles.GrinchMissileLauncherComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "category", 
    "currentState", 
    "domain", 
    "editorTitle", 
    "setState", 
    "updateVisual"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.missiles.GrinchMissileLauncherComponent.setState

- Kind: method
- Signature: (self, go, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.missiles.GrinchMissileLauncherComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "go", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/missiles.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.missiles.GrinchMissileLauncherComponent.updateVisual

- Kind: method
- Signature: (self, go, targetingComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.missiles.GrinchMissileLauncherComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "go", 
      "targetingComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/missiles.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.missiles.GrinchMissileLauncherStateComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### grinch_common.cgf.missiles.GrinchTrackerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.missiles.HomingMovementComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isTracking", 
    "ownerID", 
    "prevPosition", 
    "target"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### grinch_common.cgf.missiles.HomingMovementComponent.isTracking

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.missiles.HomingMovementComponent"
}

### grinch_common.cgf.missiles.HomingMovementComponent.ownerID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.missiles.HomingMovementComponent"
}

### grinch_common.cgf.missiles.HomingMovementComponent.prevPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.missiles.HomingMovementComponent"
}

### grinch_common.cgf.missiles.HomingMovementComponent.target

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.missiles.HomingMovementComponent"
}

### grinch_common.cgf.missiles.LAUNCHER_CONTROLLER_COMPONENT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_common.cgf.missiles.MissileLauncherStatuses

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CANCEL_PREPARING", 
    "IDLE", 
    "PREPARING", 
    "RELOADING", 
    "SHOT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### grinch_common.cgf.missiles.MissilePivotPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.missiles.OnLinkedDisappearPrefabSpawner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### grinch_common.cgf.missiles.OnMissileDisappearComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "editorTitle", 
    "linkedComponent", 
    "prefab", 
    "useTransform"
  ], 
  "bases": [
    "grinch_common.cgf.common_components.OnLinkedDisappearPrefabSpawner"
  ]
}

### grinch_common.cgf.missiles.TRACKING_COMPONENT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_common.cgf.missiles.registerComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch_common.cgf.missiles.ComponentProperty — DECLARES_METHOD → grinch_common.cgf.missiles.ComponentProperty.applyIndex (Runtime class dictionary)
- grinch_common.cgf.missiles.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.missiles.ComponentProperty.index (Runtime property descriptor)
- grinch_common.cgf.missiles.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.missiles.ComponentProperty.metadata (Runtime property descriptor)
- grinch_common.cgf.missiles.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.missiles.ComponentProperty.name (Runtime property descriptor)
- grinch_common.cgf.missiles.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.missiles.ComponentProperty.ownerName (Runtime property descriptor)
- grinch_common.cgf.missiles.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.missiles.ExplosionAreaTriggerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.missiles.GrinchMissileCollisionComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.missiles.GrinchMissileLauncherComponent — DECLARES_METHOD → grinch_common.cgf.missiles.GrinchMissileLauncherComponent.setState (Runtime class dictionary)
- grinch_common.cgf.missiles.GrinchMissileLauncherComponent — DECLARES_METHOD → grinch_common.cgf.missiles.GrinchMissileLauncherComponent.updateVisual (Runtime class dictionary)
- grinch_common.cgf.missiles.GrinchMissileLauncherComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.missiles.GrinchMissileLauncherStateComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.missiles.GrinchTrackerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.missiles.HomingMovementComponent — DECLARES_PROPERTY → grinch_common.cgf.missiles.HomingMovementComponent.isTracking (Runtime property descriptor)
- grinch_common.cgf.missiles.HomingMovementComponent — DECLARES_PROPERTY → grinch_common.cgf.missiles.HomingMovementComponent.ownerID (Runtime property descriptor)
- grinch_common.cgf.missiles.HomingMovementComponent — DECLARES_PROPERTY → grinch_common.cgf.missiles.HomingMovementComponent.prevPosition (Runtime property descriptor)
- grinch_common.cgf.missiles.HomingMovementComponent — DECLARES_PROPERTY → grinch_common.cgf.missiles.HomingMovementComponent.target (Runtime property descriptor)
- grinch_common.cgf.missiles.HomingMovementComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- grinch_common.cgf.missiles.MissileLauncherStatuses — INHERITS → enum.IntEnum (Runtime class __bases__)
- grinch_common.cgf.missiles.MissilePivotPoint — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.missiles.OnLinkedDisappearPrefabSpawner — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.missiles.OnMissileDisappearComponent — INHERITS → grinch_common.cgf.common_components.OnLinkedDisappearPrefabSpawner (Runtime class __bases__)
- grinch_common.cgf.missiles — IMPORTS → CGF (Runtime module namespace reference)
- grinch_common.cgf.missiles — IMPORTS → Triggers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:56Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 24 relationships.
