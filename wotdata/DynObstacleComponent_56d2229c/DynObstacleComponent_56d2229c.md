# DynObstacleComponent runtime API

- Module: DynObstacleComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:07Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### DynObstacleComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CGF", 
    "DynObstacleComponent", 
    "DynamicScriptComponent", 
    "GenericComponents", 
    "Physics", 
    "absolute_import"
  ]
}

### DynObstacleComponent.DynObstacleComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_onAvatarReady", 
    "onDestroy"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### DynObstacleComponent.DynObstacleComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DynObstacleComponent.DynObstacleComponent"
}

### DynObstacleComponent.DynObstacleComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DynObstacleComponent.DynObstacleComponent"
}

### DynObstacleComponent.DynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### DynObstacleComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DynObstacleComponent.DynamicScriptComponent"
}

### DynObstacleComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DynObstacleComponent.DynamicScriptComponent"
}

### DynObstacleComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DynObstacleComponent.DynamicScriptComponent"
}

### DynObstacleComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DynObstacleComponent.DynamicScriptComponent"
}

### DynObstacleComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DynObstacleComponent.DynamicScriptComponent"
}

### DynObstacleComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DynObstacleComponent.DynamicScriptComponent"
}

### DynObstacleComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DynObstacleComponent.DynamicScriptComponent"
}

### DynObstacleComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DynObstacleComponent.DynamicScriptComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- DynObstacleComponent.DynObstacleComponent — DECLARES_METHOD → DynObstacleComponent.DynObstacleComponent._onAvatarReady (Runtime class dictionary)
- DynObstacleComponent.DynObstacleComponent — DECLARES_METHOD → DynObstacleComponent.DynObstacleComponent.onDestroy (Runtime class dictionary)
- DynObstacleComponent.DynObstacleComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- DynObstacleComponent.DynamicScriptComponent — DECLARES_METHOD → DynObstacleComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- DynObstacleComponent.DynamicScriptComponent — DECLARES_METHOD → DynObstacleComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- DynObstacleComponent.DynamicScriptComponent — DECLARES_METHOD → DynObstacleComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- DynObstacleComponent.DynamicScriptComponent — DECLARES_METHOD → DynObstacleComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- DynObstacleComponent.DynamicScriptComponent — DECLARES_PROPERTY → DynObstacleComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- DynObstacleComponent.DynamicScriptComponent — DECLARES_PROPERTY → DynObstacleComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- DynObstacleComponent.DynamicScriptComponent — DECLARES_PROPERTY → DynObstacleComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- DynObstacleComponent.DynamicScriptComponent — DECLARES_PROPERTY → DynObstacleComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- DynObstacleComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- DynObstacleComponent — IMPORTS → CGF (Runtime module namespace reference)
- DynObstacleComponent — IMPORTS → GenericComponents (Runtime module namespace reference)
- DynObstacleComponent — IMPORTS → Physics (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:18Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 15 relationships.
