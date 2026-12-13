# StoryModeDamageResistsComponent runtime API

- Module: StoryModeDamageResistsComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:48Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### StoryModeDamageResistsComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "StoryModeDamageResistsComponent", 
    "absolute_import"
  ]
}

### StoryModeDamageResistsComponent.DynamicScriptComponent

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

### StoryModeDamageResistsComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeDamageResistsComponent.DynamicScriptComponent"
}

### StoryModeDamageResistsComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeDamageResistsComponent.DynamicScriptComponent"
}

### StoryModeDamageResistsComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeDamageResistsComponent.DynamicScriptComponent"
}

### StoryModeDamageResistsComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeDamageResistsComponent.DynamicScriptComponent"
}

### StoryModeDamageResistsComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeDamageResistsComponent.DynamicScriptComponent"
}

### StoryModeDamageResistsComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeDamageResistsComponent.DynamicScriptComponent"
}

### StoryModeDamageResistsComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeDamageResistsComponent.DynamicScriptComponent"
}

### StoryModeDamageResistsComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeDamageResistsComponent.DynamicScriptComponent"
}

### StoryModeDamageResistsComponent.StoryModeDamageResistsComponent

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

- StoryModeDamageResistsComponent.DynamicScriptComponent — DECLARES_METHOD → StoryModeDamageResistsComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- StoryModeDamageResistsComponent.DynamicScriptComponent — DECLARES_METHOD → StoryModeDamageResistsComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- StoryModeDamageResistsComponent.DynamicScriptComponent — DECLARES_METHOD → StoryModeDamageResistsComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- StoryModeDamageResistsComponent.DynamicScriptComponent — DECLARES_METHOD → StoryModeDamageResistsComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- StoryModeDamageResistsComponent.DynamicScriptComponent — DECLARES_PROPERTY → StoryModeDamageResistsComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- StoryModeDamageResistsComponent.DynamicScriptComponent — DECLARES_PROPERTY → StoryModeDamageResistsComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- StoryModeDamageResistsComponent.DynamicScriptComponent — DECLARES_PROPERTY → StoryModeDamageResistsComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- StoryModeDamageResistsComponent.DynamicScriptComponent — DECLARES_PROPERTY → StoryModeDamageResistsComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- StoryModeDamageResistsComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- StoryModeDamageResistsComponent.StoryModeDamageResistsComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:48Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
