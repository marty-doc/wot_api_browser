# LSBuffOnShotComponent runtime API

- Module: LSBuffOnShotComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:53Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSBuffOnShotComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSBuffOnShotComponent", 
    "absolute_import"
  ]
}

### LSBuffOnShotComponent.DynamicScriptComponent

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

### LSBuffOnShotComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffOnShotComponent.DynamicScriptComponent"
}

### LSBuffOnShotComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffOnShotComponent.DynamicScriptComponent"
}

### LSBuffOnShotComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffOnShotComponent.DynamicScriptComponent"
}

### LSBuffOnShotComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffOnShotComponent.DynamicScriptComponent"
}

### LSBuffOnShotComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffOnShotComponent.DynamicScriptComponent"
}

### LSBuffOnShotComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffOnShotComponent.DynamicScriptComponent"
}

### LSBuffOnShotComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffOnShotComponent.DynamicScriptComponent"
}

### LSBuffOnShotComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffOnShotComponent.DynamicScriptComponent"
}

### LSBuffOnShotComponent.LSBuffOnShotComponent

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

- LSBuffOnShotComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffOnShotComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffOnShotComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffOnShotComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffOnShotComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffOnShotComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffOnShotComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffOnShotComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffOnShotComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffOnShotComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffOnShotComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffOnShotComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffOnShotComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffOnShotComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffOnShotComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffOnShotComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffOnShotComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffOnShotComponent.LSBuffOnShotComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:53Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
