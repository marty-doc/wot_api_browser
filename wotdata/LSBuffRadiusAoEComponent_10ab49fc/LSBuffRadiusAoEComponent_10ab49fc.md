# LSBuffRadiusAoEComponent runtime API

- Module: LSBuffRadiusAoEComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:54Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSBuffRadiusAoEComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSBuffRadiusAoEComponent", 
    "absolute_import"
  ]
}

### LSBuffRadiusAoEComponent.DynamicScriptComponent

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

### LSBuffRadiusAoEComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffRadiusAoEComponent.DynamicScriptComponent"
}

### LSBuffRadiusAoEComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffRadiusAoEComponent.DynamicScriptComponent"
}

### LSBuffRadiusAoEComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffRadiusAoEComponent.DynamicScriptComponent"
}

### LSBuffRadiusAoEComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffRadiusAoEComponent.DynamicScriptComponent"
}

### LSBuffRadiusAoEComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffRadiusAoEComponent.DynamicScriptComponent"
}

### LSBuffRadiusAoEComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffRadiusAoEComponent.DynamicScriptComponent"
}

### LSBuffRadiusAoEComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffRadiusAoEComponent.DynamicScriptComponent"
}

### LSBuffRadiusAoEComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffRadiusAoEComponent.DynamicScriptComponent"
}

### LSBuffRadiusAoEComponent.LSBuffRadiusAoEComponent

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

- LSBuffRadiusAoEComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffRadiusAoEComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffRadiusAoEComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffRadiusAoEComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffRadiusAoEComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffRadiusAoEComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffRadiusAoEComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffRadiusAoEComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffRadiusAoEComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffRadiusAoEComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffRadiusAoEComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffRadiusAoEComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffRadiusAoEComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffRadiusAoEComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffRadiusAoEComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffRadiusAoEComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffRadiusAoEComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffRadiusAoEComponent.LSBuffRadiusAoEComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:54Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
