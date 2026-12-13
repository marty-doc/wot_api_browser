# LSBuffShootComponent runtime API

- Module: LSBuffShootComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:54Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSBuffShootComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSBuffShootComponent", 
    "absolute_import"
  ]
}

### LSBuffShootComponent.DynamicScriptComponent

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

### LSBuffShootComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffShootComponent.DynamicScriptComponent"
}

### LSBuffShootComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffShootComponent.DynamicScriptComponent"
}

### LSBuffShootComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffShootComponent.DynamicScriptComponent"
}

### LSBuffShootComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffShootComponent.DynamicScriptComponent"
}

### LSBuffShootComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffShootComponent.DynamicScriptComponent"
}

### LSBuffShootComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffShootComponent.DynamicScriptComponent"
}

### LSBuffShootComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffShootComponent.DynamicScriptComponent"
}

### LSBuffShootComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffShootComponent.DynamicScriptComponent"
}

### LSBuffShootComponent.LSBuffShootComponent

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

- LSBuffShootComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffShootComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffShootComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffShootComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffShootComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffShootComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffShootComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffShootComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffShootComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffShootComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffShootComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffShootComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffShootComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffShootComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffShootComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffShootComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffShootComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffShootComponent.LSBuffShootComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:54Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
