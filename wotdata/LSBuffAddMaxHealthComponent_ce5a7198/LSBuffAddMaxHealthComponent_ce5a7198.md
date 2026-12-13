# LSBuffAddMaxHealthComponent runtime API

- Module: LSBuffAddMaxHealthComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:52Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSBuffAddMaxHealthComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSBuffAddMaxHealthComponent", 
    "absolute_import"
  ]
}

### LSBuffAddMaxHealthComponent.DynamicScriptComponent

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

### LSBuffAddMaxHealthComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffAddMaxHealthComponent.DynamicScriptComponent"
}

### LSBuffAddMaxHealthComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffAddMaxHealthComponent.DynamicScriptComponent"
}

### LSBuffAddMaxHealthComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffAddMaxHealthComponent.DynamicScriptComponent"
}

### LSBuffAddMaxHealthComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffAddMaxHealthComponent.DynamicScriptComponent"
}

### LSBuffAddMaxHealthComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffAddMaxHealthComponent.DynamicScriptComponent"
}

### LSBuffAddMaxHealthComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffAddMaxHealthComponent.DynamicScriptComponent"
}

### LSBuffAddMaxHealthComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffAddMaxHealthComponent.DynamicScriptComponent"
}

### LSBuffAddMaxHealthComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffAddMaxHealthComponent.DynamicScriptComponent"
}

### LSBuffAddMaxHealthComponent.LSBuffAddMaxHealthComponent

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

- LSBuffAddMaxHealthComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffAddMaxHealthComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffAddMaxHealthComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffAddMaxHealthComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffAddMaxHealthComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffAddMaxHealthComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffAddMaxHealthComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffAddMaxHealthComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffAddMaxHealthComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffAddMaxHealthComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffAddMaxHealthComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffAddMaxHealthComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffAddMaxHealthComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffAddMaxHealthComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffAddMaxHealthComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffAddMaxHealthComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffAddMaxHealthComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffAddMaxHealthComponent.LSBuffAddMaxHealthComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:52Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
