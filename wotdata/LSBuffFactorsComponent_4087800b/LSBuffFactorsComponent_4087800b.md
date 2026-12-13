# LSBuffFactorsComponent runtime API

- Module: LSBuffFactorsComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:52Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSBuffFactorsComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSBuffFactorsComponent", 
    "absolute_import"
  ]
}

### LSBuffFactorsComponent.DynamicScriptComponent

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

### LSBuffFactorsComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffFactorsComponent.DynamicScriptComponent"
}

### LSBuffFactorsComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffFactorsComponent.DynamicScriptComponent"
}

### LSBuffFactorsComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffFactorsComponent.DynamicScriptComponent"
}

### LSBuffFactorsComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffFactorsComponent.DynamicScriptComponent"
}

### LSBuffFactorsComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffFactorsComponent.DynamicScriptComponent"
}

### LSBuffFactorsComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffFactorsComponent.DynamicScriptComponent"
}

### LSBuffFactorsComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffFactorsComponent.DynamicScriptComponent"
}

### LSBuffFactorsComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffFactorsComponent.DynamicScriptComponent"
}

### LSBuffFactorsComponent.LSBuffFactorsComponent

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

- LSBuffFactorsComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffFactorsComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffFactorsComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffFactorsComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffFactorsComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffFactorsComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffFactorsComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffFactorsComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffFactorsComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffFactorsComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffFactorsComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffFactorsComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffFactorsComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffFactorsComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffFactorsComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffFactorsComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffFactorsComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffFactorsComponent.LSBuffFactorsComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:52Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
