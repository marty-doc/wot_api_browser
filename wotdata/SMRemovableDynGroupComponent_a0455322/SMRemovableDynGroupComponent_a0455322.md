# SMRemovableDynGroupComponent runtime API

- Module: SMRemovableDynGroupComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:09Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### SMRemovableDynGroupComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "SMRemovableDynGroupComponent", 
    "absolute_import"
  ]
}

### SMRemovableDynGroupComponent.DynamicScriptComponent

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

### SMRemovableDynGroupComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMRemovableDynGroupComponent.DynamicScriptComponent"
}

### SMRemovableDynGroupComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMRemovableDynGroupComponent.DynamicScriptComponent"
}

### SMRemovableDynGroupComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMRemovableDynGroupComponent.DynamicScriptComponent"
}

### SMRemovableDynGroupComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMRemovableDynGroupComponent.DynamicScriptComponent"
}

### SMRemovableDynGroupComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMRemovableDynGroupComponent.DynamicScriptComponent"
}

### SMRemovableDynGroupComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMRemovableDynGroupComponent.DynamicScriptComponent"
}

### SMRemovableDynGroupComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMRemovableDynGroupComponent.DynamicScriptComponent"
}

### SMRemovableDynGroupComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMRemovableDynGroupComponent.DynamicScriptComponent"
}

### SMRemovableDynGroupComponent.SMRemovableDynGroupComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- SMRemovableDynGroupComponent.DynamicScriptComponent — DECLARES_METHOD → SMRemovableDynGroupComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- SMRemovableDynGroupComponent.DynamicScriptComponent — DECLARES_METHOD → SMRemovableDynGroupComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- SMRemovableDynGroupComponent.DynamicScriptComponent — DECLARES_METHOD → SMRemovableDynGroupComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- SMRemovableDynGroupComponent.DynamicScriptComponent — DECLARES_METHOD → SMRemovableDynGroupComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- SMRemovableDynGroupComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMRemovableDynGroupComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- SMRemovableDynGroupComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMRemovableDynGroupComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- SMRemovableDynGroupComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMRemovableDynGroupComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- SMRemovableDynGroupComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMRemovableDynGroupComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- SMRemovableDynGroupComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SMRemovableDynGroupComponent.SMRemovableDynGroupComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:09Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
