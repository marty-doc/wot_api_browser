# LSBuffInvisibilityForAIComponent runtime API

- Module: LSBuffInvisibilityForAIComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:53Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSBuffInvisibilityForAIComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSBuffInvisibilityForAIComponent", 
    "absolute_import"
  ]
}

### LSBuffInvisibilityForAIComponent.DynamicScriptComponent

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

### LSBuffInvisibilityForAIComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffInvisibilityForAIComponent.DynamicScriptComponent"
}

### LSBuffInvisibilityForAIComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffInvisibilityForAIComponent.DynamicScriptComponent"
}

### LSBuffInvisibilityForAIComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffInvisibilityForAIComponent.DynamicScriptComponent"
}

### LSBuffInvisibilityForAIComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffInvisibilityForAIComponent.DynamicScriptComponent"
}

### LSBuffInvisibilityForAIComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffInvisibilityForAIComponent.DynamicScriptComponent"
}

### LSBuffInvisibilityForAIComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffInvisibilityForAIComponent.DynamicScriptComponent"
}

### LSBuffInvisibilityForAIComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffInvisibilityForAIComponent.DynamicScriptComponent"
}

### LSBuffInvisibilityForAIComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffInvisibilityForAIComponent.DynamicScriptComponent"
}

### LSBuffInvisibilityForAIComponent.LSBuffInvisibilityForAIComponent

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

- LSBuffInvisibilityForAIComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffInvisibilityForAIComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffInvisibilityForAIComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffInvisibilityForAIComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffInvisibilityForAIComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffInvisibilityForAIComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffInvisibilityForAIComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffInvisibilityForAIComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffInvisibilityForAIComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffInvisibilityForAIComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffInvisibilityForAIComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffInvisibilityForAIComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffInvisibilityForAIComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffInvisibilityForAIComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffInvisibilityForAIComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffInvisibilityForAIComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffInvisibilityForAIComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffInvisibilityForAIComponent.LSBuffInvisibilityForAIComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:53Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
