# SMSound3DObjectComponent runtime API

- Module: SMSound3DObjectComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:09Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### SMSound3DObjectComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "SMSound3DObjectComponent", 
    "SoundGroups", 
    "absolute_import", 
    "typing"
  ]
}

### SMSound3DObjectComponent.DynamicScriptComponent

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

### SMSound3DObjectComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSound3DObjectComponent.DynamicScriptComponent"
}

### SMSound3DObjectComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMSound3DObjectComponent.DynamicScriptComponent"
}

### SMSound3DObjectComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMSound3DObjectComponent.DynamicScriptComponent"
}

### SMSound3DObjectComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSound3DObjectComponent.DynamicScriptComponent"
}

### SMSound3DObjectComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMSound3DObjectComponent.DynamicScriptComponent"
}

### SMSound3DObjectComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSound3DObjectComponent.DynamicScriptComponent"
}

### SMSound3DObjectComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSound3DObjectComponent.DynamicScriptComponent"
}

### SMSound3DObjectComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMSound3DObjectComponent.DynamicScriptComponent"
}

### SMSound3DObjectComponent.SMSound3DObjectComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_SOUND_OBJ_NAME_PATTERN", 
    "onDestroy", 
    "soundObject"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### SMSound3DObjectComponent.SMSound3DObjectComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSound3DObjectComponent.SMSound3DObjectComponent"
}

### SMSound3DObjectComponent.SMSound3DObjectComponent.soundObject

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMSound3DObjectComponent.SMSound3DObjectComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- SMSound3DObjectComponent.DynamicScriptComponent — DECLARES_METHOD → SMSound3DObjectComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- SMSound3DObjectComponent.DynamicScriptComponent — DECLARES_METHOD → SMSound3DObjectComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- SMSound3DObjectComponent.DynamicScriptComponent — DECLARES_METHOD → SMSound3DObjectComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- SMSound3DObjectComponent.DynamicScriptComponent — DECLARES_METHOD → SMSound3DObjectComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- SMSound3DObjectComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMSound3DObjectComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- SMSound3DObjectComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMSound3DObjectComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- SMSound3DObjectComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMSound3DObjectComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- SMSound3DObjectComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMSound3DObjectComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- SMSound3DObjectComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SMSound3DObjectComponent.SMSound3DObjectComponent — DECLARES_METHOD → SMSound3DObjectComponent.SMSound3DObjectComponent.onDestroy (Runtime class dictionary)
- SMSound3DObjectComponent.SMSound3DObjectComponent — DECLARES_PROPERTY → SMSound3DObjectComponent.SMSound3DObjectComponent.soundObject (Runtime property descriptor)
- SMSound3DObjectComponent.SMSound3DObjectComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- SMSound3DObjectComponent — IMPORTS → SoundGroups (Runtime module namespace reference)
- SMSound3DObjectComponent — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:09Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 14 relationships.
