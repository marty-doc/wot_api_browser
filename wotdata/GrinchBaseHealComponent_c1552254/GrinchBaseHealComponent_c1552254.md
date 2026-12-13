# GrinchBaseHealComponent runtime API

- Module: GrinchBaseHealComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:59Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### GrinchBaseHealComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchBaseHealComponent", 
    "absolute_import"
  ]
}

### GrinchBaseHealComponent.DynamicScriptComponent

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

### GrinchBaseHealComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchBaseHealComponent.DynamicScriptComponent"
}

### GrinchBaseHealComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchBaseHealComponent.DynamicScriptComponent"
}

### GrinchBaseHealComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchBaseHealComponent.DynamicScriptComponent"
}

### GrinchBaseHealComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchBaseHealComponent.DynamicScriptComponent"
}

### GrinchBaseHealComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchBaseHealComponent.DynamicScriptComponent"
}

### GrinchBaseHealComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchBaseHealComponent.DynamicScriptComponent"
}

### GrinchBaseHealComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchBaseHealComponent.DynamicScriptComponent"
}

### GrinchBaseHealComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchBaseHealComponent.DynamicScriptComponent"
}

### GrinchBaseHealComponent.GrinchBaseHealComponent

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

- GrinchBaseHealComponent.DynamicScriptComponent — DECLARES_METHOD → GrinchBaseHealComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchBaseHealComponent.DynamicScriptComponent — DECLARES_METHOD → GrinchBaseHealComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchBaseHealComponent.DynamicScriptComponent — DECLARES_METHOD → GrinchBaseHealComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchBaseHealComponent.DynamicScriptComponent — DECLARES_METHOD → GrinchBaseHealComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchBaseHealComponent.DynamicScriptComponent — DECLARES_PROPERTY → GrinchBaseHealComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchBaseHealComponent.DynamicScriptComponent — DECLARES_PROPERTY → GrinchBaseHealComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- GrinchBaseHealComponent.DynamicScriptComponent — DECLARES_PROPERTY → GrinchBaseHealComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchBaseHealComponent.DynamicScriptComponent — DECLARES_PROPERTY → GrinchBaseHealComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchBaseHealComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchBaseHealComponent.GrinchBaseHealComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:29Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
