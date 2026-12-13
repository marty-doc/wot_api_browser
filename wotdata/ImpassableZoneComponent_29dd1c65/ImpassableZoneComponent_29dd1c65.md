# ImpassableZoneComponent runtime API

- Module: ImpassableZoneComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:36Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### ImpassableZoneComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "ImpassableZoneComponent", 
    "absolute_import"
  ]
}

### ImpassableZoneComponent.DynamicScriptComponent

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

### ImpassableZoneComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImpassableZoneComponent.DynamicScriptComponent"
}

### ImpassableZoneComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ImpassableZoneComponent.DynamicScriptComponent"
}

### ImpassableZoneComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ImpassableZoneComponent.DynamicScriptComponent"
}

### ImpassableZoneComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImpassableZoneComponent.DynamicScriptComponent"
}

### ImpassableZoneComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ImpassableZoneComponent.DynamicScriptComponent"
}

### ImpassableZoneComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImpassableZoneComponent.DynamicScriptComponent"
}

### ImpassableZoneComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImpassableZoneComponent.DynamicScriptComponent"
}

### ImpassableZoneComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ImpassableZoneComponent.DynamicScriptComponent"
}

### ImpassableZoneComponent.ImpassableZoneComponent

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

- ImpassableZoneComponent.DynamicScriptComponent — DECLARES_METHOD → ImpassableZoneComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- ImpassableZoneComponent.DynamicScriptComponent — DECLARES_METHOD → ImpassableZoneComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- ImpassableZoneComponent.DynamicScriptComponent — DECLARES_METHOD → ImpassableZoneComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- ImpassableZoneComponent.DynamicScriptComponent — DECLARES_METHOD → ImpassableZoneComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- ImpassableZoneComponent.DynamicScriptComponent — DECLARES_PROPERTY → ImpassableZoneComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- ImpassableZoneComponent.DynamicScriptComponent — DECLARES_PROPERTY → ImpassableZoneComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- ImpassableZoneComponent.DynamicScriptComponent — DECLARES_PROPERTY → ImpassableZoneComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- ImpassableZoneComponent.DynamicScriptComponent — DECLARES_PROPERTY → ImpassableZoneComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- ImpassableZoneComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- ImpassableZoneComponent.ImpassableZoneComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:36Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
